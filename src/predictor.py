import re
from .utils import load_common_passwords, load_patterns

def predict_vectors(password: str) -> list:
    vectors = set()
    pwd_lower = password.lower()

    common_pwds = load_common_passwords()
    patterns = load_patterns()

    # Dictionary / name detection
    for pwd in common_pwds:
        if pwd == pwd_lower:
            vectors.add("Dictionary attack (exact match)")
            break

    # Pattern detection
    for pattern in patterns:
        if re.search(pattern["regex"], password, re.IGNORECASE):
            vectors.add(f"Pattern-based attack ({pattern['name']})")

    # Length-based brute force
    if len(password) < 8:
        vectors.add("Brute-force attack (short password)")

    return list(vectors)
