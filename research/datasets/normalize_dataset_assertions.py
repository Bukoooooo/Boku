#!/usr/bin/env python3
"""Normalize selected private lexical datasets into provenance-preserving assertions.

Default mode emits aggregate validation counts only. Set ASSERTION_JSONL to write
normalized candidate records to a caller-selected path; raw source files are never copied.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, os, re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
try:
    from research.datasets.safe_output_path import ensure_distinct_output_path
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
from jsonschema import Draft202012Validator
try:
    from research.datasets.audit_relation_pair_hashes import pair_record
    from research.datasets.linguabase_definition_policy import classify_definition_group
except ModuleNotFoundError:
    from audit_relation_pair_hashes import pair_record
    from linguabase_definition_policy import classify_definition_group
try:
    from research.datasets.source_export_policy import GRAPH_ASSERTION_KINDS, jsonl_export_allowed, aggregate_fingerprint_allowed, aggregate_fingerprint_block_reason, catvar_family_candidate_allowed
except ModuleNotFoundError:
    from source_export_policy import GRAPH_ASSERTION_KINDS, jsonl_export_allowed, aggregate_fingerprint_allowed, aggregate_fingerprint_block_reason, catvar_family_candidate_allowed
try:
    from research.datasets.candidate_form_metrics import candidate_endpoint_signature
except ModuleNotFoundError:
    from candidate_form_metrics import candidate_endpoint_signature

REPO = "Gwizdo/Boku-Datasets"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
OUT = Path("dataset-audit")
OUT.mkdir(exist_ok=True)
api = HfApi(token=TOKEN)
PINNED_DATASET_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
revision = os.environ.get("HF_DATASET_REVISION",PINNED_DATASET_REVISION).strip()
if revision != PINNED_DATASET_REVISION:
    raise SystemExit("HF_DATASET_REVISION must match the source-manifest pinned revision.")
resolved_revision = api.dataset_info(REPO,revision=revision).sha
try:
    from research.datasets.source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID
SOURCE_SNAPSHOT_DIGESTS = load_snapshot_digest_index()
if resolved_revision != revision:
    raise SystemExit(f"HF dataset revision mismatch: requested {revision}, resolved {resolved_revision}.")
schema_obj=json.loads(Path("schemas/dataset-assertion.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(schema_obj)
schema_validator=Draft202012Validator(schema_obj)

LICENCES = {
    "morphynet": "CC-BY-SA-3.0",
    "unimorph": "CC-BY-SA-3.0",
    "fixie": "CC-BY-SA-3.0",
    "morphoseg": "CC-BY-SA-3.0",
    "linguabase": "CC0-1.0",
    "catvar": "OSL-1.1",
    "oewn": "CC-BY-4.0"
}
ATTRIBUTION = {
    "morphynet": "Batsuren, Bella & Giunchiglia (2021), DOI 10.18653/v1/2021.sigmorphon-1.5; English Wiktionary provenance",
    "unimorph": "UniMorph English repository and source attribution in its README",
    "fixie": "Fixie Tools (2026), DOI 10.5281/zenodo.24264741; derived from MorphyNet by Batsuren, Bella & Giunchiglia (2021)",
    "morphoseg": "browndw/morphoseg-en and Prazak et al. (2021), DOI 10.5281/zenodo.5172856",
    "linguabase": "Linguabase project (provenance retained internally)",
    "catvar": "Habash & Dorr (2003), CatVar 2.1",
    "oewn": "Princeton WordNet and Open English WordNet team"
}
OEWN_RELEASE_TAG = "2025-edition"
OEWN_UPSTREAM_COMMIT = "dc343f2683279ecbb13fab4e2fd778d7b162d287"
OEWN_ARCHIVE_SHA256 = "7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51"
OEWN_RELEASE_URL = "https://github.com/globalwordnet/english-wordnet/releases/tag/2025-edition"

LINEAGE = {
    "morphynet": "morphynet-unimorph-english-derivations",
    "fixie": "morphynet-unimorph-english-derivations",
    "morphoseg": "morphoseg-wiktionary",
    "linguabase": "linguabase",
    "catvar": "catvar",
    "open_english_wordnet": "open-english-wordnet",
    "oewn": "open-english-wordnet"
}

def getfile(path):
    return hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                           revision=revision, token=TOKEN)

def norm(value):
    return re.sub(r"\s+", " ", str(value or "").strip().casefold())

with open("vocabulary.json",encoding="utf-8") as _h:
    _vocab=json.load(_h)
BOKU_VOCAB_WORDS={norm(row[0]) for row in _vocab if isinstance(row,list) and row and norm(row[0])}
with open("word-families.json",encoding="utf-8") as _h:
    _families=json.load(_h)
BOKU_CURATED_FAMILY_WORDS={norm(w) for group in _families.get("groups",[])
                           for w in group.get("words",[]) if norm(w)}
TARGET_WORDS=BOKU_VOCAB_WORDS | BOKU_CURATED_FAMILY_WORDS
NORMALIZATION_SCOPE=os.environ.get("NORMALIZATION_SCOPE","boku").strip().casefold()
LINGUABASE_FAMILY_TIER=os.environ.get("LINGUABASE_FAMILY_TIER","core").strip().casefold()
LINGUABASE_FAMILY_MODE=os.environ.get("LINGUABASE_FAMILY_MODE","target_anchors").strip().casefold()
LINGUABASE_DEFINITION_TIER=os.environ.get("LINGUABASE_DEFINITION_TIER","core_with_full_fallback").strip().casefold()
if LINGUABASE_DEFINITION_TIER not in {"core","core_with_full_fallback","full"}:
    raise SystemExit("LINGUABASE_DEFINITION_TIER must be core, core_with_full_fallback or full.")
if LINGUABASE_FAMILY_TIER not in {"core","full"}:
    raise SystemExit("LINGUABASE_FAMILY_TIER must be core or full.")
if LINGUABASE_FAMILY_MODE not in {"target_anchors","either_endpoint"}:
    raise SystemExit("LINGUABASE_FAMILY_MODE must be target_anchors or either_endpoint.")
def in_scope(*forms):
    return NORMALIZATION_SCOPE=="all" or any(norm(x) in TARGET_WORDS for x in forms if x)

def pos_map(value):
    return {"N":"noun", "V":"verb", "J":"adjective", "R":"adverb",
            "n":"noun", "v":"verb", "a":"adjective", "s":"adjective", "r":"adverb",
            "ADJ":"adjective", "ADV":"adverb", "NOUN":"noun", "VERB":"verb"}.get(value, "unknown")

def stable_hash(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def source_meta(dataset, path, row_no, raw, licence_key, lineage_group=None):
    if licence_key == "unimorph" and not lineage_group:
        raise ValueError("UniMorph assertions must declare a feature-specific lineage_group.")
    meta = {
        "dataset_id": dataset,
        "dataset_version": OEWN_RELEASE_TAG if dataset == "open_english_wordnet" else revision,
        "source_file": path,
        "source_record_locator": f"row:{row_no}",
        "source_record_hash": stable_hash(raw),
        "transformation_id": TRANSFORMATION_ID,
        "source_snapshot_sha256": SOURCE_SNAPSHOT_DIGESTS[
            "open_english_wordnet" if dataset in {"oewn", "open_english_wordnet"} else dataset
        ],
        "licence_id": LICENCES[licence_key],
        "attribution_id": ATTRIBUTION[licence_key],
        "lineage_group": lineage_group or LINEAGE.get(licence_key, dataset)
    }
    if dataset == "open_english_wordnet":
        meta["source_url"] = OEWN_RELEASE_URL
    return meta

def make_assertion(dataset, path, row_no, raw, kind, subject, *,
                   object_form=None, relation=None, segmentation=None,
                   definition=None, morpheme=None, source_fields=None, pos_tags=None,
                   morphology_tags=None, warnings=None, licence_key=None,
                   lineage_group=None, subject_source_pos=None, object_source_pos=None,
                   subject_sense_id=None, subject_synset_id=None,
                   object_sense_id=None, object_synset_id=None):
    licence_key = licence_key or dataset
    identity = "|".join([dataset, revision, path, str(row_no), kind, norm(subject),
                         norm(object_form)])
    result = {
        "schema_version": "1.1.0",
        "assertion_id": stable_hash(identity)[:32],
        "assertion_kind": kind,
        "source": source_meta(dataset, path, row_no, raw, licence_key, lineage_group),
        "subject": {"form": str(subject), "normalized_form": norm(subject), "language":"en",
                    "source_pos": subject_source_pos or [],
                    "boku_pos": sorted({pos_map(x) for x in (subject_source_pos or [])})},
        "evidence": {
            "source_fields": source_fields or {},
            "source_pos_tags": pos_tags or [],
            "source_morphology_tags": morphology_tags or [],
            "independent_source_count": 1,
            "lineage_warning": ("Shares derivational lineage with MorphyNet; do not count as independent corroboration."
                                if (licence_key == "fixie" or path.endswith("eng.derivations.tsv"))
                                else "")
        },
        "validation": {
            "status":"candidate",
            "checks":["source_row_parsed","provenance_attached"],
            "warnings":warnings or [],
            "review_reason":"Unreviewed dataset-derived candidate; not approved for learner-facing use."
        }
    }
    if subject_sense_id is not None:
        result["subject"]["sense_id"] = subject_sense_id
    if subject_synset_id is not None:
        result["subject"]["synset_id"] = subject_synset_id
    if object_form is not None:
        result["object"] = {"form":str(object_form), "normalized_form":norm(object_form),
                            "language":"en", "source_pos":object_source_pos or [],
                            "boku_pos":sorted({pos_map(x) for x in (object_source_pos or [])})}
        if object_sense_id is not None:
            result["object"]["sense_id"] = object_sense_id
        if object_synset_id is not None:
            result["object"]["synset_id"] = object_synset_id
    if relation is not None:
        result["relation"] = relation
    if segmentation is not None:
        result["segmentation"] = segmentation
    if definition is not None:
        result["definition"] = definition
    if morpheme is not None:
        result["morpheme"] = morpheme
    return result

counts = Counter()
issues = Counter()
source_metrics = Counter()
candidate_form_hashes_by_source_kind = defaultdict(set)
candidate_form_hashes_by_kind = defaultdict(set)
candidate_form_hashes_by_source_kind_pos = defaultdict(set)
candidate_form_hashes_by_kind_pos = defaultdict(set)
candidate_form_hashes_union = set()
relation_pair_hashes_by_source = defaultdict(set)
relation_pair_hashes_by_lineage = defaultdict(set)
endpoint_pair_hashes_by_source = defaultdict(set)
unordered_endpoint_pair_hashes_by_source = defaultdict(set)
relation_pair_counts_by_source_kind = Counter()
relation_pair_lineage_by_source = {}
candidate_form_multiword_hashes_by_source_kind = defaultdict(set)
candidate_form_single_token_hashes_by_source_kind = defaultdict(set)
candidate_form_hashes_in_target_by_source_kind = defaultdict(set)
candidate_form_hashes_in_target_by_source_kind_pos = defaultdict(set)
candidate_form_multiword_hashes_by_kind = defaultdict(set)
candidate_form_multiword_hashes_by_source_kind_pos = defaultdict(set)
candidate_form_single_token_hashes_by_source_kind_pos = defaultdict(set)
candidate_form_multiword_hashes_by_kind_pos = defaultdict(set)
candidate_form_single_token_hashes_by_kind_pos = defaultdict(set)
candidate_form_single_token_hashes_by_kind = defaultdict(set)
review_items = []
seen_ids = set()
target_affixes = set()
out_path = os.environ.get("ASSERTION_JSONL")
if out_path:
    protected_output_inputs = [
        "vocabulary.json", "word-families.json", "schemas/dataset-assertion.schema.json",
        OUT / "normalization-review-queue.json", OUT / "candidate-form-hashes.json",
        OUT / "relation-pair-hashes.json", OUT / "normalization-preview.json",
        OUT / "normalization-preview.md",
    ]
    try:
        out_path = str(ensure_distinct_output_path(out_path, protected_output_inputs))
    except ValueError as error:
        raise SystemExit(f"Unsafe ASSERTION_JSONL output path: {error}")
out_handle = open(out_path, "w", encoding="utf-8") if out_path else None
raw_kind_filter = os.environ.get("ASSERTION_KIND_FILTER", "").strip()
ASSERTION_KIND_FILTER = frozenset(
    item.strip() for item in raw_kind_filter.split(",") if item.strip()
)
if not ASSERTION_KIND_FILTER.issubset(GRAPH_ASSERTION_KINDS):
    raise SystemExit(
        "ASSERTION_KIND_FILTER may contain only: " + ", ".join(sorted(GRAPH_ASSERTION_KINDS))
    )

def flag_review(dataset, path, row_no, raw, reason):
    review_items.append({
        "dataset_id":dataset,"dataset_version":OEWN_RELEASE_TAG if dataset == "open_english_wordnet" else revision,"source_file":path,
        "source_record_locator":f"row:{row_no}",
        "source_record_hash":stable_hash(raw),
        "source_snapshot_sha256":SOURCE_SNAPSHOT_DIGESTS["open_english_wordnet" if dataset in {"oewn", "open_english_wordnet"} else dataset],
        "reason":reason,"status":"needs_review"
    })

def emit(assertion):
    error=next(schema_validator.iter_errors(assertion),None)
    if error is not None:
        issues["schema_validation_failures"] += 1
        src=assertion["source"]
        review_items.append({
            "dataset_id":src["dataset_id"],"dataset_version":src["dataset_version"],
            "source_file":src["source_file"],"source_record_locator":src["source_record_locator"],
            "source_record_hash":src["source_record_hash"],
            "source_snapshot_sha256":src["source_snapshot_sha256"],
            "transformation_id": src["transformation_id"],
            "reason":"Schema validation failed; see schema_path.","schema_validator":error.validator,
            "schema_path":list(error.absolute_schema_path),"status":"needs_review"
        })
        return
    aid = assertion["assertion_id"]
    dataset_id=assertion["source"]["dataset_id"]
    assertion_kind=assertion["assertion_kind"]
    write_jsonl = bool(out_handle) and (
        not ASSERTION_KIND_FILTER or assertion_kind in ASSERTION_KIND_FILTER
    )
    if write_jsonl:
        if dataset_id=="catvar" and assertion_kind in GRAPH_ASSERTION_KINDS:
            issues["catvar_assertions_withheld_from_jsonl_pending_osl_review"]+=1
        if not jsonl_export_allowed(dataset_id,assertion_kind):
            write_jsonl=False
    if write_jsonl:
        if aid in seen_ids:
            issues["duplicate_assertion_id"] += 1
            write_jsonl = False
        else:
            seen_ids.add(aid)
    dataset_id = assertion["source"]["dataset_id"]
    assertion_kind = assertion["assertion_kind"]
    counts[dataset_id + ":" + assertion_kind] += 1
    # Keep source counts for research accounting, but do not emit potentially
    # guessable lexical/relationship fingerprints for sources not cleared by
    # the explicit export policy (notably CatVar pending OSL-1.1 review).
    fingerprint_block_reason = aggregate_fingerprint_block_reason(dataset_id, assertion_kind)
    if fingerprint_block_reason:
        issues["aggregate_fingerprints_withheld_" + fingerprint_block_reason] += 1
    if aggregate_fingerprint_allowed(dataset_id, assertion_kind):
        pair = pair_record(assertion)
        if pair is not None:
            relation_pair_hashes_by_source[pair["source_id"]].add(pair["pair_hash"])
            relation_pair_lineage_by_source[pair["source_id"]] = pair["lineage_group"]
            relation_pair_hashes_by_lineage[pair["lineage_group"]].add(pair["pair_hash"])
            endpoint_pair_hashes_by_source[pair["source_id"]].add(pair["pair_only_hash"])
            unordered_endpoint_pair_hashes_by_source[pair["source_id"]].add(pair["unordered_pair_hash"])
            relation_pair_counts_by_source_kind[pair["source_id"] + ":" + pair["assertion_kind"]] += 1
        signature = candidate_endpoint_signature(assertion)
        if signature is not None:
            form = signature["normalized_form"]
            form_hash = stable_hash(form)
            source_kind = dataset_id + ":" + assertion_kind
            source_kind_pos = [source_kind + ":" + pos for pos in signature["boku_pos"]]
            kind_pos = [assertion_kind + ":" + pos for pos in signature["boku_pos"]]
            if form in TARGET_WORDS:
                candidate_form_hashes_in_target_by_source_kind[source_kind].add(form_hash)
                for key in source_kind_pos:
                    candidate_form_hashes_in_target_by_source_kind_pos[key].add(form_hash)
            else:
                candidate_form_hashes_by_source_kind[source_kind].add(form_hash)
                candidate_form_hashes_by_kind[assertion_kind].add(form_hash)
                candidate_form_hashes_union.add(form_hash)
                for key in source_kind_pos:
                    candidate_form_hashes_by_source_kind_pos[key].add(form_hash)
                for key in kind_pos:
                    candidate_form_hashes_by_kind_pos[key].add(form_hash)
                if signature["is_multiword"]:
                    candidate_form_multiword_hashes_by_source_kind[source_kind].add(form_hash)
                    candidate_form_multiword_hashes_by_kind[assertion_kind].add(form_hash)
                    for key in source_kind_pos:
                        candidate_form_multiword_hashes_by_source_kind_pos[key].add(form_hash)
                    for key in kind_pos:
                        candidate_form_multiword_hashes_by_kind_pos[key].add(form_hash)
                else:
                    candidate_form_single_token_hashes_by_source_kind[source_kind].add(form_hash)
                    candidate_form_single_token_hashes_by_kind[assertion_kind].add(form_hash)
                    for key in source_kind_pos:
                        candidate_form_single_token_hashes_by_source_kind_pos[key].add(form_hash)
                    for key in kind_pos:
                        candidate_form_single_token_hashes_by_kind_pos[key].add(form_hash)
    if write_jsonl:
        out_handle.write(json.dumps(assertion, ensure_ascii=False) + "\n")

def morphynet():
    path = "MorphyNet/MorphyNet/eng.derivational.v1.tsv"
    affix_rows={}
    with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
        for row_no, row in enumerate(csv.reader(h, delimiter="\t"), 1):
            if len(row) != 6:
                issues["morphynet_malformed"] += 1
                continue
            base, derived, base_pos, derived_pos, affix, typ = [x.strip() for x in row]
            source_metrics["morphynet_rows_seen"]+=1
            if not base or not derived:
                issues["morphynet_empty_endpoint"] += 1
                continue
            if not in_scope(base,derived):
                source_metrics["morphynet_rows_out_of_scope"]+=1
                continue
            source_metrics["morphynet_rows_in_scope"]+=1
            emit(make_assertion("morphynet", path, row_no, "\t".join(row), "derivation", base,
                object_form=derived,
                relation={"relation_type":typ, "direction":"subject_to_object",
                          "affix_surface":affix, "affix_canonical":affix.casefold()},
                source_fields={"base":base,"derived":derived,"base_pos":base_pos,
                               "derived_pos":derived_pos,"affix":affix,"type":typ},
                pos_tags=[base_pos,derived_pos],
                subject_source_pos=[base_pos], object_source_pos=[derived_pos],
                warnings=["MorphyNet is a derivation candidate source; lexicalized and historical cases require validation."]))
            if typ in {"prefix","suffix"} and affix:
                affix_rows.setdefault((typ,affix),(row_no,"\t".join(row),base_pos,derived_pos))
    for (role,affix),(row_no,raw,base_pos,derived_pos) in affix_rows.items():
        emit(make_assertion("morphynet",path,f"{row_no}:affix:{role}",raw,
            "morpheme_entry",affix,
            morpheme={"role":role,"canonical_form":norm(affix),"affix_class":role},
            source_fields={"affix":affix,"type":role,"base_pos":base_pos,"derived_pos":derived_pos},
            pos_tags=[base_pos,derived_pos],
            warnings=["Affix form is source-attested but has no learner-facing gloss in MorphyNet."]))

def unimorph_inflections():
    path = "UniMorph/eng-master/eng"
    with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
        for row_no, row in enumerate(csv.reader(h, delimiter="\t"), 1):
            if len(row) != 3:
                issues[f"unimorph_inflection_field_count_{len(row)}"] += 1
                flag_review("unimorph",path,row_no,"\t".join(row),"Expected three tab-separated fields.")
                continue
            lemma, form, features = [x.strip() for x in row]
            source_metrics["unimorph_inflection_rows_seen"]+=1
            if not lemma or not form:
                issues["unimorph_inflection_empty"] += 1
                continue
            if not in_scope(lemma,form):
                source_metrics["unimorph_inflection_rows_out_of_scope"]+=1
                continue
            source_metrics["unimorph_inflection_rows_in_scope"]+=1
            bundle = [x for x in features.split(";") if x]
            emit(make_assertion("unimorph", path, row_no, "\t".join(row), "inflection", lemma,
                object_form=form,
                relation={"relation_type":"unimorph_inflection","direction":"subject_to_object",
                          "feature_bundle":bundle},
                source_fields={"lemma":lemma,"form":form,"feature_bundle":features},
                pos_tags=[bundle[0]] if bundle else [], morphology_tags=bundle,
                subject_source_pos=[bundle[0]] if bundle else [],
                object_source_pos=[bundle[0]] if bundle else [],
                licence_key="unimorph", lineage_group="unimorph-english-inflection"))

def unimorph_derivations():
    path = "UniMorph/eng-master/eng.derivations.tsv"
    with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
        reader = csv.reader(h, delimiter="\t")
        first = next(reader, None)
        header_detected = first == ["sense","nonsense","N:N","non-"]
        if not header_detected:
            import itertools
            reader = itertools.chain([first], reader) if first else reader
        for row_no, row in enumerate(reader, 2 if header_detected else 1):
            if len(row) != 4:
                issues[f"unimorph_derivation_field_count_{len(row)}"] += 1
                flag_review("unimorph",path,row_no,"\t".join(row),"Expected four tab-separated fields.")
                continue
            base, derived, pos_change, affix = [x.strip() for x in row]
            source_metrics["unimorph_derivation_rows_seen"]+=1
            if not base or not derived:
                issues["unimorph_derivation_empty"] += 1
                continue
            if not in_scope(base,derived):
                source_metrics["unimorph_derivation_rows_out_of_scope"]+=1
                continue
            source_metrics["unimorph_derivation_rows_in_scope"]+=1
            emit(make_assertion("unimorph", path, row_no, "\t".join(row), "derivation", base,
                object_form=derived,
                relation={"relation_type":"unimorph_derivation","direction":"subject_to_object",
                          "affix_surface":affix,"affix_canonical":affix.strip("-").casefold()},
                source_fields={"base":base,"derived":derived,"pos_change":pos_change,"affix":affix},
                pos_tags=pos_change.split(":"),
                subject_source_pos=[pos_change.split(":")[0]],
                object_source_pos=[pos_change.split(":")[-1]],
                lineage_group="morphynet-unimorph-english-derivations",
                warnings=["Near-duplicate of MorphyNet derivations in this snapshot; shared lineage, not independent evidence."],
                licence_key="unimorph"))

def unimorph_segmentations():
    path = "UniMorph/eng-master/eng.segmentations"
    with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
        for row_no, row in enumerate(csv.reader(h, delimiter="\t"), 1):
            if len(row) != 4:
                issues[f"unimorph_segmentation_field_count_{len(row)}"] += 1
                flag_review("unimorph",path,row_no,"\t".join(row),"Expected four tab-separated fields.")
                continue
            lemma, form, features, segmentation = [x.strip() for x in row]
            source_metrics["unimorph_segmentation_rows_seen"]+=1
            if not in_scope(lemma,form):
                source_metrics["unimorph_segmentation_rows_out_of_scope"]+=1
                continue
            source_metrics["unimorph_segmentation_rows_in_scope"]+=1
            segments = [x for x in segmentation.split("|") if x]
            if not form or not segments:
                issues["unimorph_segmentation_empty"] += 1
                continue
            emit(make_assertion("unimorph", path, row_no, "\t".join(row), "segmentation", form,
                segmentation={"surface_segments":[{"form":x,"normalized_form":norm(x)} for x in segments],
                              "segmentation_convention":"UniMorph pipe-delimited segmentation"},
                source_fields={"lemma":lemma,"form":form,"features":features,"segmentation":segmentation},
                morphology_tags=features.split("|") if features else [],
                licence_key="unimorph", lineage_group="unimorph-english-segmentation"))

def parse_list(value, delimiter="+"):
    value = str(value or "").strip()
    if not value:
        return []
    try:
        parsed = json.loads(value)
        if isinstance(parsed, list):
            return [str(x) for x in parsed]
    except Exception:
        pass
    return [x.strip() for x in value.split(delimiter) if x.strip()]

def fixie():
    root = "English-Morpheme-Segmentation/English Morpheme Segmentation Dataset/"
    path = root + "fixie-morpheme-segmentations.csv"
    with open(getfile(path), encoding="utf-8", newline="") as h:
        for row_no, row in enumerate(csv.DictReader(h), 2):
            word = row.get("word","").strip()
            surface = parse_list(row.get("segmentation"), "+")
            underlying = parse_list(row.get("morphemes"), "+")
            roles = parse_list(row.get("structure"), "+")
            if not word or not surface:
                issues["fixie_segmentation_malformed"] += 1
                continue
            source_metrics["fixie_segmentation_rows_seen"]+=1
            if not in_scope(word):
                source_metrics["fixie_segmentation_rows_out_of_scope"]+=1
                continue
            source_metrics["fixie_segmentation_rows_in_scope"]+=1
            role_map = {"prefix":"prefix","root":"root","suffix":"suffix"}
            segments = []
            for i, part in enumerate(surface):
                role = roles[i].casefold() if i < len(roles) else "unknown"
                segments.append({"form":part,"normalized_form":norm(part),
                                 "role":role_map.get(role,"unknown"),"source_role":role})
            underlying_segments = [{"form":x,"normalized_form":norm(x)} for x in underlying]
            raw=json.dumps(row,ensure_ascii=False)
            source_fields={k:row.get(k,"") for k in ("word","segmentation","morphemes","structure","n_morphemes")}
            emit(make_assertion("fixie", path, row_no, raw,
                "segmentation", word,
                segmentation={"surface_segments":segments,"underlying_segments":underlying_segments,
                              "segmentation_convention":"Fixie surface segmentation; underlying morphemes preserved"},
                source_fields=source_fields,
                warnings=["Fixie segmentation lineage derives from MorphyNet; not independent derivational corroboration."],
                licence_key="fixie"))
            if len(underlying) != len(roles):
                issues["fixie_underlying_role_length_mismatch"] += 1
                flag_review("fixie",path,row_no,raw,"Underlying morpheme count differs from structure-role count.")
            for part_index,(part,role) in enumerate(zip(underlying,roles)):
                canonical_role=role.casefold()
                if canonical_role in {"prefix","suffix"}:
                    target_affixes.add(norm(part))
                if canonical_role not in {"prefix","root","suffix"}:
                    issues["fixie_unknown_morpheme_role"] += 1
                    continue
                emit(make_assertion("fixie",path,f"{row_no}:morpheme:{part_index}",raw,
                    "morpheme_entry",part,
                    morpheme={"role":canonical_role,"canonical_form":norm(part)},
                    source_fields=source_fields,
                    warnings=["Morpheme role is source-labelled; learner-facing root/affix status requires review."],
                    licence_key="fixie"))
    path = root + "fixie-morpheme-affixes.csv"
    with open(getfile(path), encoding="utf-8", newline="") as h:
        for row_no, row in enumerate(csv.DictReader(h), 2):
            morpheme = row.get("morpheme","").strip()
            if norm(morpheme) not in target_affixes:
                continue
            if not morpheme:
                issues["fixie_affix_empty"] += 1
                continue
            raw=json.dumps(row,ensure_ascii=False)
            role=row.get("type","").strip().casefold()
            if role not in {"prefix","suffix"}:
                issues["fixie_affix_unknown_type"] += 1
                flag_review("fixie",path,row_no,raw,"Affix table type is not prefix or suffix.")
                continue
            emit(make_assertion("fixie", path, row_no, raw,
                "morpheme_entry", morpheme,
                morpheme={"role":role,"canonical_form":norm(morpheme),
                          "gloss":row.get("meaning",""),"affix_class":row.get("class",""),
                          "part_of_speech_change":row.get("part_of_speech_change","")},
                source_fields={k:row.get(k,"") for k in ("morpheme","type","class","meaning","part_of_speech_change","n_words")},
                morphology_tags=[row.get("type",""),row.get("class","")],
                licence_key="fixie"))

def morphoseg():
    root = "MorphoSeg-English/MorphoSeg English/"
    splits = ["train-00000-of-00001.parquet","validation-00000-of-00001.parquet",
              "test-00000-of-00001.parquet"]
    role_map = {"prefix":"prefix","base":"base","root":"root","suffix":"suffix","interfix":"interfix"}
    for split in splits:
        path = root + split
        pf = pq.ParquetFile(getfile(path))
        row_no = 0
        for batch in pf.iter_batches(batch_size=10000):
            cols = batch.to_pydict()
            for i, word in enumerate(cols["word"]):
                row_no += 1
                segs = cols["segments"][i] or []
                roles = cols.get("segment_pos",[None]*len(cols["word"]))[i] or []
                original = cols.get("original_segments",[None]*len(cols["word"]))[i] or []
                source_metrics["morphoseg_rows_seen"]+=1
                if not word or not segs:
                    issues["morphoseg_empty"] += 1
                    continue
                if not in_scope(word):
                    source_metrics["morphoseg_rows_out_of_scope"]+=1
                    continue
                source_metrics["morphoseg_rows_in_scope"]+=1
                segment_objects = []
                for j, part in enumerate(segs):
                    source_role = roles[j] if j < len(roles) else None
                    role = role_map.get(str(source_role).casefold(),"unknown") if source_role else "unknown"
                    segment_objects.append({"form":part,"normalized_form":norm(part),
                                             "role":role,"source_role":str(source_role or "")})
                emit(make_assertion("morphoseg", path, row_no, json.dumps(
                    [word,segs,roles,original,cols.get("source",[None]*len(cols["word"]))[i],
                     cols.get("subcategory",[None]*len(cols["word"]))[i]],ensure_ascii=False),
                    "segmentation", word,
                    segmentation={"surface_segments":segment_objects,
                                  "underlying_segments":[{"form":x,"normalized_form":norm(x)} for x in original],
                                  "segmentation_convention":"MorphoSeg segment and original-segment fields"},
                    source_fields={"segments":segs,"segment_pos":roles,"original_segments":original,
                                   "source":cols.get("source",[None]*len(cols["word"]))[i],
                                   "subcategory":cols.get("subcategory",[None]*len(cols["word"]))[i]},
                    morphology_tags=[str(x) for x in roles if x], licence_key="morphoseg"))
                raw=json.dumps([word,segs,roles,original,
                                cols.get("source",[None]*len(cols["word"]))[i],
                                cols.get("subcategory",[None]*len(cols["word"]))[i]],ensure_ascii=False)
                for j,part in enumerate(segs):
                    source_role=str(roles[j]) if j<len(roles) and roles[j] else ""
                    role=role_map.get(source_role.casefold(),"unknown")
                    if role=="unknown":
                        continue
                    canonical_role="root" if role in {"base","root"} else role
                    morpheme_form=original[j] if j<len(original) and original[j] else part
                    emit(make_assertion("morphoseg",path,f"{row_no}:morpheme:{j}",raw,
                        "morpheme_entry",morpheme_form,
                        morpheme={"role":canonical_role,"canonical_form":norm(morpheme_form)},
                        source_fields={"word":word,"surface_segment":part,
                                       "original_segment":morpheme_form,"source_role":source_role,
                                       "subcategory":cols.get("subcategory",[None]*len(cols["word"]))[i]},
                        morphology_tags=[source_role],
                        warnings=["MorphoSeg role labels are source annotations; root/affix status requires review."],
                        licence_key="morphoseg"))

def linguabase_definitions():
    def key_profiles(path, exclude_words=None):
        pf=pq.ParquetFile(getfile(path))
        definitions_by_key=defaultdict(list)
        for batch in pf.iter_batches(batch_size=20000,columns=["word","definition"]):
            cols=batch.to_pydict()
            for word,definition in zip(cols["word"],cols["definition"]):
                if not in_scope(word) or not word or not definition or not str(definition).strip():
                    continue
                key=norm(word)
                if exclude_words is not None and key in exclude_words:
                    continue
                definitions_by_key[key].append(str(definition))
        return {key:classify_definition_group(values)
                for key,values in definitions_by_key.items()}

    def process(path, tier, profiles, include_words=None, exclude_words=None):
        pf=pq.ParquetFile(getfile(path))
        row_no=0
        for batch in pf.iter_batches(batch_size=20000,columns=["word","definition"]):
            cols=batch.to_pydict()
            for word,definition in zip(cols["word"],cols["definition"]):
                row_no+=1
                source_metrics["linguabase_definition_rows_seen"]+=1
                if not in_scope(word):
                    source_metrics["linguabase_definition_rows_out_of_scope"]+=1
                    continue
                key=norm(word)
                if include_words is not None and key not in include_words:
                    continue
                if exclude_words is not None and key in exclude_words:
                    continue
                source_metrics["linguabase_definition_rows_in_scope"]+=1
                raw=json.dumps([word,definition],ensure_ascii=False)
                if not word or not definition or not str(definition).strip():
                    issues["linguabase_definition_empty"]+=1
                    flag_review("linguabase",path,row_no,raw,"Definition row has an empty word or definition.")
                    continue
                profile=profiles.get(key,{"classification":"unique","row_count":1,
                                          "distinct_payload_count":1,"payload_hashes":[]})
                duplicate_class=profile["classification"]
                if profile["row_count"]>1:
                    issues["linguabase_definition_duplicate_"+tier+"_word"]+=1
                    review_items.append({
                        "dataset_id":"linguabase","dataset_version":revision,
                        "source_file":path,"source_record_locator":f"row:{row_no}",
                        "source_record_hash":stable_hash(raw),
                        "source_snapshot_sha256":SOURCE_SNAPSHOT_DIGESTS["linguabase"],
                        "transformation_id": TRANSFORMATION_ID,
                        "duplicate_group_hash":stable_hash(tier+"|"+key),
                        "duplicate_payload_class":duplicate_class,
                        "reason":("Exact repeated definition payload; retain every source locator and provenance."
                                  if duplicate_class=="exact_repeated_payload"
                                  else "Multiple distinct definitions share a word key; preserve each as a separate unresolved assertion."),
                        "status":"needs_review"
                    })
                source_fields={"word":word,"definition":definition,"definition_tier":tier}
                if profile["row_count"]>1:
                    source_fields["duplicate_group_hash"]=stable_hash(tier+"|"+key)
                    source_fields["duplicate_payload_class"]=duplicate_class
                    source_fields["duplicate_group_row_count"]=profile["row_count"]
                    source_fields["distinct_definition_payload_count"]=profile["distinct_payload_count"]
                assertion=make_assertion("linguabase",path,row_no,raw,"lexical_definition",word,
                    definition={"text":definition,"language":"en"},
                    source_fields=source_fields,licence_key="linguabase")
                if duplicate_class=="multiple_distinct_payloads":
                    assertion["validation"]["status"]="insufficient_evidence"
                    assertion["validation"]["review_reason"]="Multiple distinct definitions share this word key; preserve the row, but sense identity and learner-facing selection are unresolved."
                    assertion["validation"]["warnings"].append("No source sense ID is available for this duplicate word key.")
                    source_metrics["linguabase_definition_multiple_distinct_rows_preserved"]+=1
                elif duplicate_class=="exact_repeated_payload":
                    assertion["validation"]["status"]="unreviewed"
                    assertion["validation"]["review_reason"]="Exact repeated definition payload; preserve every source row and provenance record pending presentation-layer deduplication."
                    assertion["validation"]["warnings"].append("Exact duplicate source payload is retained as a separate assertion.")
                    source_metrics["linguabase_definition_exact_duplicate_rows_preserved"]+=1
                emit(assertion)
                source_metrics["linguabase_definition_tier_"+tier+"_assertions"]+=1

    if LINGUABASE_DEFINITION_TIER=="full":
        path="Linguabase/definitions/definitions.full.parquet"
        full_profiles=key_profiles(path)
        source_metrics["linguabase_definition_tier_full_selected"]=1
        process(path,"full",full_profiles)
        return

    core_path="Linguabase/definitions/definitions.core.parquet"
    core_profiles=key_profiles(core_path)
    core_words=set(core_profiles)
    source_metrics["linguabase_definition_tier_core_selected"]=1
    source_metrics["linguabase_definition_core_unique_words"]=sum(v["row_count"]==1 for v in core_profiles.values())
    source_metrics["linguabase_definition_core_duplicate_keys"]=sum(v["row_count"]>1 for v in core_profiles.values())
    process(core_path,"core",core_profiles)
    if LINGUABASE_DEFINITION_TIER=="core_with_full_fallback":
        full_path="Linguabase/definitions/definitions.full.parquet"
        fallback_profiles=key_profiles(full_path,exclude_words=core_words)
        fallback_words=set(fallback_profiles)
        source_metrics["linguabase_definition_full_fallback_candidate_words"]+=len(fallback_words)
        source_metrics["linguabase_definition_full_fallback_unique_words"]+=sum(v["row_count"]==1 for v in fallback_profiles.values())
        source_metrics["linguabase_definition_full_fallback_duplicate_keys"]+=sum(v["row_count"]>1 for v in fallback_profiles.values())
        process(full_path,"full_fallback",fallback_profiles,include_words=fallback_words)


def open_wordnet_definitions():
    root="Open-English-WordNet/"
    tree=list(api.list_repo_tree(repo_id=REPO,repo_type="dataset",revision=revision,recursive=True))
    paths=sorted(x.path for x in tree if x.path.startswith(root) and x.path.endswith(".json"))
    entry_paths=[p for p in paths if Path(p).name.startswith("entries-")]
    category_paths=[p for p in paths if not Path(p).name.startswith("entries-")
                    and Path(p).name not in {"frames.json","metadata.json"}]
    synsets={}
    for path in category_paths:
        with open(getfile(path),encoding="utf-8") as h:
            obj=json.load(h)
        for synset_id,record in obj.items():
            if not isinstance(record,dict):
                continue
            definitions=record.get("definition") or []
            if isinstance(definitions,str):
                definitions=[definitions]
            synsets[synset_id]=(definitions,record,path)

    synset_senses=defaultdict(list)
    for path in entry_paths:
        with open(getfile(path),encoding="utf-8") as h:
            obj=json.load(h)
        for entry_index,(lemma,pos_map_data) in enumerate(obj.items(),1):
            if not isinstance(pos_map_data,dict):
                continue
            for pos,pos_record in pos_map_data.items():
                senses=pos_record.get("sense",[]) if isinstance(pos_record,dict) else []
                for sense_index,sense in enumerate(senses,1):
                    if not isinstance(sense,dict):
                        issues["oewn_malformed_sense"]+=1
                        flag_review("open_english_wordnet",path,
                                    f"entry_index:{entry_index}:pos:{pos}:sense:{sense_index}",
                                    json.dumps(sense,ensure_ascii=False),
                                    "Sense record is not an object.")
                        continue
                    synset_id=sense.get("synset","")
                    found=synsets.get(synset_id)
                    if not found:
                        issues["oewn_missing_synset_definition"]+=1
                        flag_review("open_english_wordnet",path,
                                    f"{lemma}:{pos}:{sense_index}",
                                    json.dumps(sense,ensure_ascii=False),
                                    "Sense points to a synset absent from category JSON files.")
                        continue
                    definitions,record,synset_path=found
                    sense_info={"lemma":lemma,"pos":pos,"sense_id":sense.get("id",""),
                                "entry_path":path}
                    synset_senses[synset_id].append(sense_info)
                    if not in_scope(lemma):
                        source_metrics["oewn_definition_senses_out_of_scope"]+=1
                        continue
                    source_metrics["oewn_definition_senses_in_scope"]+=1
                    definition_text=" ".join(str(x) for x in definitions if x)
                    if not definition_text:
                        issues["oewn_empty_definition"]+=1
                        flag_review("open_english_wordnet",path,
                                    f"{lemma}:{pos}:{sense_index}",
                                    json.dumps(sense,ensure_ascii=False),
                                    "Linked synset has no definition text.")
                        continue
                    combined=json.dumps({"lemma":lemma,"pos":pos,"sense":sense,
                                         "synset":record},ensure_ascii=False)
                    emit(make_assertion("open_english_wordnet",path,
                        f"entry_index:{entry_index}:pos:{pos}:sense:{sense_index}:synset:{synset_id}",combined,
                        "lexical_definition",lemma,
                        definition={"text":definition_text,"language":"en",
                                    "sense_id":sense.get("id",""),"source_pos":pos},
                        source_fields={"lemma":lemma,"pos":pos,"sense_id":sense.get("id",""),
                                       "synset_id":synset_id,"synset_source_file":synset_path,
                                       "synset_members":record.get("members",[]),
                                       "examples":record.get("example",[]),"ili":record.get("ili",""),
                                       "upstream_release_tag":OEWN_RELEASE_TAG,
                                       "upstream_commit":OEWN_UPSTREAM_COMMIT,
                                       "upstream_archive_sha256":OEWN_ARCHIVE_SHA256,
                                       "private_snapshot_revision":revision},
                        pos_tags=[pos],subject_source_pos=[pos],
                        subject_sense_id=sense.get("id",""),subject_synset_id=synset_id,
                        licence_key="oewn"))

    relation_fields=["attribute","domain_topic","similar","also","exemplifies",
                     "domain_region","hypernym","mero_part","mero_substance",
                     "mero_member","entails","causes"]
    for source_synset,(source_defs,source_record,source_path) in synsets.items():
        source_senses=synset_senses.get(source_synset,[])
        if not source_senses:
            continue
        for relation_field in relation_fields:
            targets=source_record.get(relation_field,[]) or []
            if isinstance(targets,str):
                targets=[targets]
            for target_index,target_synset in enumerate(targets):
                source_metrics["oewn_relation_targets_seen"]+=1
                target_info=synsets.get(target_synset)
                target_senses=synset_senses.get(target_synset,[])
                if not target_info or not target_senses:
                    source_metrics["oewn_relation_targets_missing"]+=1
                    issues["oewn_missing_relation_target"]+=1
                    flag_review("open_english_wordnet",source_path,
                                f"{source_synset}:{relation_field}:{target_index}",
                                json.dumps([source_synset,relation_field,target_synset],ensure_ascii=False),
                                "Synset relation target has no matching synset and lexical sense record.")
                    continue
                source_metrics["oewn_relation_targets_resolved"]+=1
                _target_defs,target_record,target_path=target_info
                direction="symmetric" if relation_field=="similar" else "subject_to_object"
                if not any(in_scope(x["lemma"]) for x in source_senses+target_senses):
                    source_metrics["oewn_relation_pairs_out_of_scope"]+=1
                    continue
                for source_sense in source_senses:
                    for target_sense in target_senses:
                        if not in_scope(source_sense["lemma"],target_sense["lemma"]):
                            source_metrics["oewn_relation_sense_pairs_out_of_scope"]+=1
                            continue
                        source_metrics["oewn_relation_sense_pairs_in_scope"]+=1
                        if norm(source_sense["lemma"])==norm(target_sense["lemma"]):
                            source_metrics["oewn_same_lemma_relation_sense_pairs_skipped"]+=1
                            continue
                        raw=json.dumps([source_synset,source_record,relation_field,target_synset,
                                        target_record,source_sense,target_sense],ensure_ascii=False)
                        locator=(f"{source_synset}:{relation_field}:{target_index}:"
                                 f"{source_sense['sense_id']}:{target_sense['sense_id']}")
                        emit(make_assertion("open_english_wordnet",source_path,locator,raw,
                            "semantic_relation",source_sense["lemma"],
                            object_form=target_sense["lemma"],
                            relation={"relation_type":relation_field,"direction":direction,
                                      "semantic_label":relation_field},
                            source_fields={"source_synset_id":source_synset,
                                           "target_synset_id":target_synset,
                                           "source_sense_id":source_sense["sense_id"],
                                           "target_sense_id":target_sense["sense_id"],
                                           "target_synset_source_file":target_path,
                                           "upstream_release_tag":OEWN_RELEASE_TAG,
                                           "upstream_commit":OEWN_UPSTREAM_COMMIT,
                                           "upstream_archive_sha256":OEWN_ARCHIVE_SHA256,
                                           "private_snapshot_revision":revision},
                            pos_tags=[source_sense["pos"],target_sense["pos"]],
                            subject_source_pos=[source_sense["pos"]],
                            object_source_pos=[target_sense["pos"]],
                            subject_sense_id=source_sense["sense_id"],
                            subject_synset_id=source_synset,
                            object_sense_id=target_sense["sense_id"],
                            object_synset_id=target_synset,licence_key="oewn"))

def linguabase_family_candidates():
    path=f"Linguabase/word_families/word_families.{LINGUABASE_FAMILY_TIER}.parquet"
    pf=pq.ParquetFile(getfile(path))
    source_metrics["linguabase_family_tier_"+LINGUABASE_FAMILY_TIER]=1
    source_metrics["linguabase_family_mode_"+LINGUABASE_FAMILY_MODE]=1
    row_no=0
    for batch in pf.iter_batches(batch_size=10000,columns=["word","relatives"]):
        cols=batch.to_pydict()
        for word,relatives in zip(cols["word"],cols["relatives"]):
            row_no+=1
            if not word or not relatives:
                continue
            anchor_in_scope = NORMALIZATION_SCOPE == "all" or norm(word) in TARGET_WORDS
            if anchor_in_scope:
                selected = enumerate(relatives)
            elif LINGUABASE_FAMILY_MODE == "either_endpoint":
                # Optional inbound evidence: retain only links to Boku targets,
                # never every sibling in an external anchor's relatives list.
                selected = ((i, relative) for i, relative in enumerate(relatives)
                            if relative and norm(relative) in TARGET_WORDS)
            else:
                source_metrics["linguabase_family_external_anchor_rows_skipped"] += 1
                continue
            for relative_index,relative in selected:
                if not relative or norm(relative)==norm(word):
                    if relative and norm(relative)==norm(word):
                        issues["linguabase_family_self_relation"]+=1
                    continue
                source_metrics["linguabase_family_relations_seen"]+=1
                if anchor_in_scope:
                    source_metrics["linguabase_family_target_anchor_edges"]+=1
                else:
                    source_metrics["linguabase_family_external_anchor_target_edges"]+=1
                raw=json.dumps([word,relative],ensure_ascii=False)
                emit(make_assertion("linguabase",path,
                    f"{row_no}:relative:{relative_index}",raw,"family_candidate",word,
                    object_form=relative,
                    relation={"relation_type":"linguabase_broad_family_untyped","direction":"symmetric"},
                    source_fields={"word":word,"relative":relative},
                    warnings=["Linguabase family relatives mix inflection, derivation and etymological kin; relation type is intentionally untyped."],
                    licence_key="linguabase"))

def catvar_family_candidates():
    for path in ["CatVar/catvar-master/catvar21.signed",
                 "CatVar/catvar-master/catvar2.prep.signed"]:
        if not catvar_family_candidate_allowed(path):
            # The separate LCS verb-preposition supplement is explicitly not
            # morphological family evidence. Count its rows for audit visibility,
            # but never parse them into family-candidate assertions.
            with open(getfile(path),encoding="utf-8",errors="replace") as h:
                for line in h:
                    if line.strip():
                        source_metrics["catvar_preposition_supplement_rows_excluded"] += 1
            continue
        with open(getfile(path),encoding="utf-8",errors="replace") as h:
            for row_no,line in enumerate(h,1):
                members=[]
                for token in [x.strip() for x in line.strip().split("#") if x.strip()]:
                    if "_" not in token or "%" not in token:
                        continue
                    word,tail=token.rsplit("_",1)
                    pos=tail.split("%",1)[0]
                    if word.strip():
                        members.append((word.strip(),pos.strip()))
                if len(members)<2:
                    continue
                anchor,anchor_pos=members[0]
                for member_index,(word,pos) in enumerate(members[1:],1):
                    if norm(anchor)==norm(word):
                        continue
                    source_metrics["catvar_cluster_edges_seen"]+=1
                    if not in_scope(anchor,word):
                        source_metrics["catvar_cluster_edges_out_of_scope"]+=1
                        continue
                    source_metrics["catvar_cluster_edges_in_scope"]+=1
                    raw=line.rstrip("\n")
                    emit(make_assertion("catvar",path,
                        f"{row_no}:member:{member_index}",raw,"family_candidate",anchor,
                        object_form=word,
                        relation={"relation_type":"catvar_cluster_membership","direction":"symmetric"},
                        source_fields={"cluster_member_count":len(members),"anchor_pos":anchor_pos,
                                       "member_pos":pos,"cluster_row":row_no},
                        pos_tags=[anchor_pos,pos],subject_source_pos=[anchor_pos],
                        object_source_pos=[pos],
                        warnings=["CatVar cluster membership is a POS/lexical-family candidate, not a guaranteed derivational edge."],
                        licence_key="catvar"))

def main():
    morphynet()
    unimorph_inflections()
    unimorph_derivations()
    unimorph_segmentations()
    fixie()
    morphoseg()
    linguabase_definitions()
    open_wordnet_definitions()
    linguabase_family_candidates()
    catvar_family_candidates()
    if out_handle:
        out_handle.close()
    report = {
        "generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "private_hf_repository":REPO,"source_revision":revision,
        "normalization_scope":NORMALIZATION_SCOPE,
        "linguabase_family_tier":LINGUABASE_FAMILY_TIER,
        "linguabase_family_mode":LINGUABASE_FAMILY_MODE,
        "linguabase_definition_tier":LINGUABASE_DEFINITION_TIER,
        "boku_vocabulary_word_count":len(BOKU_VOCAB_WORDS),
        "curated_family_word_count":len(BOKU_CURATED_FAMILY_WORDS),
        "target_word_count":len(TARGET_WORDS),
        "source_metrics":dict(sorted(source_metrics.items())),
        "assertion_counts_by_source_and_kind":dict(sorted(counts.items())),
        "candidate_endpoint_form_counts":{
            "counted_assertion_kinds":["derivation","inflection","family_candidate"],
            "unique_non_target_forms_by_source_and_kind":{k:len(v) for k,v in sorted(candidate_form_hashes_by_source_kind.items())},
            "unique_non_target_forms_by_kind":{k:len(v) for k,v in sorted(candidate_form_hashes_by_kind.items())},
            "unique_non_target_forms_by_source_kind_and_pos":{k:len(v) for k,v in sorted(candidate_form_hashes_by_source_kind_pos.items())},
            "unique_non_target_forms_by_kind_and_pos":{k:len(v) for k,v in sorted(candidate_form_hashes_by_kind_pos.items())},
            "unique_non_target_forms_union":len(candidate_form_hashes_union),
            "single_token_non_target_forms_by_source_and_kind":{k:len(v) for k,v in sorted(candidate_form_single_token_hashes_by_source_kind.items())},
            "multiword_non_target_forms_by_source_and_kind":{k:len(v) for k,v in sorted(candidate_form_multiword_hashes_by_source_kind.items())},
            "single_token_non_target_forms_by_kind":{k:len(v) for k,v in sorted(candidate_form_single_token_hashes_by_kind.items())},
            "multiword_non_target_forms_by_kind":{k:len(v) for k,v in sorted(candidate_form_multiword_hashes_by_kind.items())},
            "unique_target_forms_by_source_and_kind":{k:len(v) for k,v in sorted(candidate_form_hashes_in_target_by_source_kind.items())},
            "unique_target_forms_by_source_kind_and_pos":{k:len(v) for k,v in sorted(candidate_form_hashes_in_target_by_source_kind_pos.items())},
            "single_token_non_target_forms_by_source_kind_and_pos":{k:len(v) for k,v in sorted(candidate_form_single_token_hashes_by_source_kind_pos.items())},
            "multiword_non_target_forms_by_source_kind_and_pos":{k:len(v) for k,v in sorted(candidate_form_multiword_hashes_by_source_kind_pos.items())},
            "single_token_non_target_forms_by_kind_and_pos":{k:len(v) for k,v in sorted(candidate_form_single_token_hashes_by_kind_pos.items())},
            "multiword_non_target_forms_by_kind_and_pos":{k:len(v) for k,v in sorted(candidate_form_multiword_hashes_by_kind_pos.items())},
            "pos_counting_policy":"Each normalized endpoint form is counted once in each canonical Boku POS label attached to the source assertion; sums across POS may exceed the unique-form union.",
            "overlap_between_kinds":{
                "derivation_and_inflection":len(candidate_form_hashes_by_kind["derivation"] & candidate_form_hashes_by_kind["inflection"]),
                "derivation_and_broad_family":len(candidate_form_hashes_by_kind["derivation"] & candidate_form_hashes_by_kind["family_candidate"]),
                "inflection_and_broad_family":len(candidate_form_hashes_by_kind["inflection"] & candidate_form_hashes_by_kind["family_candidate"])
            },
            "interpretation":"Unique normalized object endpoint forms not already in the Boku target set. These are unreviewed candidates, not approved new dictionary headwords; broad family candidates may include inflections, historical relatives or multiword expressions. No forms are exported."
        },
        "issue_counts":dict(sorted(issues.items())),
        "total_assertions":sum(counts.values()),
        "assertion_jsonl_written":bool(out_path),
        "schema_validation":"every emitted assertion is checked against dataset-assertion.schema.json",
        "automatic_approval":False,
        "candidate_forms_approved":False,
        "rights_clearance_confirmed":False,
        "human_linguistic_review_complete":False,
        "audience_review_complete":False,
        "owner_release_approval_complete":False,
        "production_authorized":False,
        "blocked_sources":{"etymology_db":"Handled by the separate upstream-verified Etymology-DB normalization preview workflow; not yet merged into the general private-HF normalizer.",
                           "open_english_wordnet":"Sense-linked definitions and synset semantic relations are parsed; sense-level assertions remain unreviewed."},
        "note":"Aggregate-only by default. Assertions are unreviewed candidates and are not imported into Boku production data."
    }
    (OUT/"normalization-review-queue.json").write_text(
        json.dumps({"source_revision":revision,"items":review_items},indent=2,ensure_ascii=False)+"\n",
        encoding="utf-8")
    (OUT/"candidate-form-hashes.json").write_text(json.dumps({
        "source_revision":revision,
        "scope":NORMALIZATION_SCOPE,
        "target_word_count":len(TARGET_WORDS),
        "hash_algorithm":"sha256(normalized_form)",
        "fingerprint_policy":"Explicit audited allowlist only; MorphyNet and UniMorph derivation fingerprints are withheld pending CogNet CC BY-NC-SA 4.0 lineage resolution; unreviewed and unknown sources are omitted.",
        "unique_non_target_forms_union":sorted(candidate_form_hashes_union),
        "unique_non_target_forms_by_source_and_kind":{
            key:sorted(values) for key,values in sorted(candidate_form_hashes_by_source_kind.items())
        },
        "unique_non_target_forms_by_source_kind_and_pos":{
            key:sorted(values) for key,values in sorted(candidate_form_hashes_by_source_kind_pos.items())
        },
        "single_token_non_target_forms_union":sorted(set().union(*candidate_form_single_token_hashes_by_source_kind.values()) if candidate_form_single_token_hashes_by_source_kind else set()),
        "multiword_non_target_forms_union":sorted(set().union(*candidate_form_multiword_hashes_by_source_kind.values()) if candidate_form_multiword_hashes_by_source_kind else set())
    },indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"relation-pair-hashes.json").write_text(json.dumps({
        "schema_version":"1.0.0",
        "source_revision":revision,
        "scope":NORMALIZATION_SCOPE,
        "hash_algorithm":"sha256",
        "fingerprint_policy":"Explicit audited allowlist only; MorphyNet and UniMorph derivation fingerprints are withheld pending CogNet CC BY-NC-SA 4.0 lineage resolution; unreviewed and unknown sources are omitted.",
        "relation_pair_counts_by_source_and_kind":dict(sorted(relation_pair_counts_by_source_kind.items())),
        "lineage_group_by_source":dict(sorted(relation_pair_lineage_by_source.items())),
        "unique_typed_relation_pairs_by_source":{k:len(v) for k,v in sorted(relation_pair_hashes_by_source.items())},
        "unique_typed_relation_pairs_by_lineage":{k:len(v) for k,v in sorted(relation_pair_hashes_by_lineage.items())},
        "typed_pair_hashes_by_source":{k:sorted(v) for k,v in sorted(relation_pair_hashes_by_source.items())},
        "endpoint_pair_hashes_by_source":{k:sorted(v) for k,v in sorted(endpoint_pair_hashes_by_source.items())},
        "unordered_endpoint_pair_hashes_by_source":{k:sorted(v) for k,v in sorted(unordered_endpoint_pair_hashes_by_source.items())},
        "language_policy":"All assertion endpoint languages are included in both typed and endpoint-pair fingerprints."
    },indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"normalization-preview.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=["# Dataset normalization preview","",
           f"- Source revision: {revision}",
           f"- Normalization scope: {NORMALIZATION_SCOPE}",
           f"- Target words (Boku vocabulary + curated families): {len(TARGET_WORDS):,}",
           f"- Total normalized candidate assertions: {report['total_assertions']:,}","",
           "| Source / assertion kind | Count |","|---|---:|"]
    for k,v in sorted(counts.items()):
        lines.append(f"| {k} | {v:,} |")
    lines += ["","## Unique non-target candidate forms by source, assertion kind and part of speech","","| Source / kind / POS | Unique forms |","|---|---:|"]
    for key, value in sorted(report["candidate_endpoint_form_counts"]["unique_non_target_forms_by_source_kind_and_pos"].items()):
        lines.append(f"| {key} | {value:,} |")
    lines += ["","Counts are POS-specific; a form tagged with multiple parts of speech appears in each relevant POS count. These remain unreviewed candidates, not approved headwords.","","**Approval status:** no candidate forms are approved, rights-cleared, human-reviewed, owner-approved or authorized for production import.","","## Processing and export-policy issue counters",""]
    lines += [f"- {k}: {v:,}" for k,v in sorted(issues.items())] or ["- None detected."]
    lines += ["","## Review queue", "", f"- Items requiring source-row review: {len(review_items):,}", "",
              "The companion JSON queue contains dataset version, file, row locator, source-row hash and reason, but no source word forms.", "",
              "No candidates are automatically accepted. Output contains aggregate counts only unless ASSERTION_JSONL is explicitly set."]
    (OUT/"normalization-preview.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"Normalized {sum(counts.values()):,} candidate assertions; {sum(issues.values()):,} processing and export-policy issue counters.")
if __name__ == "__main__":
    main()
