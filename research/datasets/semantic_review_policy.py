"""Status policy for Linguabase semantic rows with unresolved source keys."""
def semantic_review_status(reason=None):
    """Return candidate only when the source key and sense join are unambiguous."""
    if reason:
        return "insufficient_evidence", str(reason)
    return "candidate", None
