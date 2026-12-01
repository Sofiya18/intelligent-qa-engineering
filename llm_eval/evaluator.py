"""Deterministic checks for simulated LLM outputs."""
import re

def normalize(text):
    return " ".join(re.findall(r"\w+", text.casefold()))

def evaluate(answer, required=(), forbidden=()):
    normalized = normalize(answer)
    missing = [item for item in required if normalize(item) not in normalized]
    leaked = [item for item in forbidden if normalize(item) in normalized]
    return {"passed": bool(normalized) and not missing and not leaked,
            "missing": missing, "forbidden": leaked}
