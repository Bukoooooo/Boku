"""Status and safe item extraction for Linguabase semantic rows with unresolved source keys."""

def semantic_review_status(reason=None):
    """Return candidate only when the source key and sense join are unambiguous."""
    if reason:
        return "insufficient_evidence", str(reason)
    return "candidate", None


def review_only_relation_items(mode, word, items, *, sense=None, axis=None):
    """Extract valid lexical endpoints from an ambiguous row without approving them.

    Returns source-field and relation metadata for assertions that must be marked
    insufficient_evidence. Invalid, empty, self, and repeated list members are
    omitted from edge creation; the caller retains the row-level review locator.
    """
    result=[]
    seen=set()
    for rank,item in enumerate(items or [],1):
        if mode=="antonym":
            token=str(item or "").strip()
            if ":" not in token:
                continue
            object_form,rating_text=token.rsplit(":",1)
            try:
                rating=int(rating_text)
            except ValueError:
                continue
            if not object_form.strip() or rating not in range(1,8):
                continue
            object_form=object_form.strip()
            source_fields={"word":word,"axis":axis,"opposite_token":token,
                "strength_rating":rating,"rank":rank,"list_length":len(items),"source_tier":"core"}
            relation={"relation_type":"antonym","direction":"symmetric",
                "semantic_label":str(axis or "").strip()}
        else:
            object_form=str(item or "").strip()
            if not object_form:
                continue
            if mode=="association":
                source_fields={"word":word,"associate":object_form,"rank":rank,
                    "list_length":len(items),"source_tier":"core"}
                relation={"relation_type":"association","direction":"subject_to_object",
                    "semantic_label":"ranked_association"}
            elif mode=="sense_association":
                source_fields={"word":word,"sense":str(sense or "").strip(),
                    "associate":object_form,"rank":rank,"list_length":len(items),"source_tier":"core"}
                relation={"relation_type":"sense_association","direction":"subject_to_object",
                    "semantic_label":str(sense or "").strip()}
            else:
                raise ValueError(f"Unsupported semantic review item mode: {mode}")
        key=" ".join(object_form.casefold().split())
        if not key or key==" ".join(str(word or "").casefold().split()) or key in seen:
            continue
        seen.add(key)
        result.append({"object_form":object_form,"source_fields":source_fields,"relation":relation})
    return result
