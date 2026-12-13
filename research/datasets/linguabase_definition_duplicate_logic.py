"""Hash-only analysis of duplicate Linguabase definition word keys."""
from __future__ import annotations
import hashlib, json, re, unicodedata
from collections import Counter, defaultdict

def normalize_word(value):
    return re.sub(r"\s+"," ",str(value or "").strip().casefold())

def normalize_definition(value):
    text=unicodedata.normalize("NFKC",str(value or ""))
    return re.sub(r"\s+"," ",text.strip().casefold())

def sha256_text(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def analyze_definition_rows(rows, tier, source_file):
    """Rows are (row_no, word, definition); output contains hashes/locators only."""
    groups=defaultdict(list)
    row_count=0
    for row_no,word,definition in rows:
        key=normalize_word(word)
        if not key:
            continue
        row_count+=1
        raw_definition=str(definition or "")
        normalized_definition=normalize_definition(raw_definition)
        raw_pair=json.dumps([word,definition],ensure_ascii=False)
        groups[key].append({
            "row_locator":f"row:{row_no}",
            "source_record_hash":sha256_text(raw_pair),
            "exact_definition_hash":sha256_text(json.dumps(definition,ensure_ascii=False)),
            "normalized_definition_hash":sha256_text(normalized_definition),
        })
    duplicate_groups=[]
    reason_counts=Counter()
    duplicate_rows=0
    duplicate_word_row_excess=0
    exact_duplicate_row_excess=0
    normalized_duplicate_row_excess=0
    multiple_definition_rows=0
    max_rows=0
    definition_distribution=Counter()
    for key,items in sorted(groups.items()):
        max_rows=max(max_rows,len(items))
        exact_counts=Counter(x["exact_definition_hash"] for x in items)
        normalized_counts=Counter(x["normalized_definition_hash"] for x in items)
        exact_n=len(exact_counts)
        normalized_n=len(normalized_counts)
        if len(items)<=1:
            continue
        definition_distribution[str(normalized_n)]+=1
        duplicate_rows+=len(items)
        duplicate_word_row_excess+=len(items)-1
        exact_duplicate_row_excess+=sum(n-1 for n in exact_counts.values() if n>1)
        normalized_duplicate_row_excess+=len(items)-normalized_n
        if normalized_n>1:
            reason="multiple_distinct_definitions"
            multiple_definition_rows+=len(items)
        elif exact_n>1:
            reason="normalization_equivalent_variants"
        else:
            reason="same_definition_repeated"
        reason_counts[reason]+=1
        duplicate_groups.append({
            "tier":tier,
            "reason":reason,
            "source_file":source_file,
            "word_key_sha256":sha256_text(json.dumps({"key_columns":["word"],"key":(key,)},ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))),
            "row_count":len(items),
            "distinct_exact_definition_count":exact_n,
            "distinct_normalized_definition_count":normalized_n,
            "exact_duplicate_row_excess":sum(n-1 for n in exact_counts.values() if n>1),
            "normalized_duplicate_row_excess":len(items)-normalized_n,
            "definition_hashes":sorted(normalized_counts),
            "rows":sorted(items,key=lambda x:x["row_locator"]),
        })
    summary={
        "tier":tier,
        "source_file":source_file,
        "target_rows_seen":row_count,
        "target_word_keys_with_rows":len(groups),
        "duplicate_word_key_count":len(duplicate_groups),
        "duplicate_word_rows":duplicate_rows,
        "duplicate_word_row_excess":duplicate_word_row_excess,
        "same_definition_repeated_group_count":reason_counts["same_definition_repeated"],
        "normalization_equivalent_variant_group_count":reason_counts["normalization_equivalent_variants"],
        "multiple_distinct_definition_group_count":reason_counts["multiple_distinct_definitions"],
        "multiple_distinct_definition_row_count":multiple_definition_rows,
        "exact_duplicate_row_excess":exact_duplicate_row_excess,
        "normalized_duplicate_row_excess":normalized_duplicate_row_excess,
        "max_rows_per_word_key":max_rows,
        "duplicate_definition_count_distribution":dict(sorted(definition_distribution.items(),key=lambda x:int(x[0]))),
    }
    return summary,duplicate_groups

def select_full_fallback_rows(rows, core_word_keys):
    for row in rows:
        if normalize_word(row[1]) not in core_word_keys:
            yield row

def definition_row_decision(word, definition, word_key_row_count):
    """Keep nonempty multi-definition rows as separate candidates; never select a winner."""
    reasons=[]
    if word_key_row_count>1:
        reasons.append("multiple_rows_for_word_key")
    if not normalize_word(word):
        reasons.append("empty_word")
    if not normalize_definition(definition):
        reasons.append("empty_definition")
    emit=bool(normalize_word(word) and normalize_definition(definition))
    return {"emit":emit,"review_reasons":reasons}
