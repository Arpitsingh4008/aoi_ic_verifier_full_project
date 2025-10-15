import re
from rapidfuzz import fuzz
from .models_stub import get_known_patterns

def verify_marking(text):
    if not text:
        return ('FAIL', 0.0)
    patterns = get_known_patterns()
    for p in patterns:
        if re.fullmatch(p, text):
            return ('PASS', 1.0)
    scores = [fuzz.ratio(text, p) for p in patterns]
    best = max(scores) if scores else 0
    if best > 80:
        return ('REVIEW', best/100.0)
    return ('FAIL', best/100.0)
