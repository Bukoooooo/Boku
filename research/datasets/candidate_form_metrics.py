"""Safe normalized endpoint signatures for aggregate-only candidate coverage metrics."""


CANDIDATE_ASSERTION_KINDS = {"derivation", "inflection", "family_candidate"}
ALLOWED_BOKU_POS = {"noun", "verb", "adjective", "adverb", "other", "unknown"}


def candidate_endpoint_signature(assertion):
    if not isinstance(assertion, dict) or assertion.get("assertion_kind") not in CANDIDATE_ASSERTION_KINDS:
        return None
    endpoint = assertion.get("object")
    if not isinstance(endpoint, dict):
        return None
    form = str(endpoint.get("normalized_form") or endpoint.get("form") or "").strip().casefold()
    form = " ".join(form.split())
    if not form:
        return None
    raw_pos = endpoint.get("boku_pos")
    if not isinstance(raw_pos, list):
        raw_pos = []
    pos = sorted({
        str(value).strip().casefold()
        if str(value).strip().casefold() in ALLOWED_BOKU_POS else "unknown"
        for value in raw_pos if str(value).strip()
    })
    if not pos:
        pos = ["unknown"]
    return {
        "normalized_form": form,
        "boku_pos": pos,
        "is_multiword": len(form.split()) > 1,
    }
