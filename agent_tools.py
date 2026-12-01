"""Bounded, read-only QA tool dispatcher."""
from rag import retrieve

def dispatch(tool, argument):
    if tool == "lookup_policy" and isinstance(argument, str) and 0 < len(argument) <= 500:
        return {"evidence": retrieve(argument), "approval_required": True}
    return {"error": "Unsupported tool or argument", "approval_required": True}
