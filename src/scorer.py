from zxcvbn import zxcvbn
import math

def calculate_score(password: str) -> dict:
    length = len(password)
    result = zxcvbn(password)

    guesses = result["guesses"]
    entropy = math.log2(guesses) if guesses > 0 else 0

    # Base risk from entropy
    risk_score = 100 - min(100, entropy * 4)

    # Hard penalties
    if length < 6:
        risk_score = 95
    elif length < 8:
        risk_score = max(risk_score, 80)

    if password.isalpha() and password.islower():
        risk_score = max(risk_score, 85)

    # Cap optimism (security realism)
    risk_score = min(100, max(8, risk_score))

    # Crack time estimation
    if risk_score >= 85:
        crack_time = "seconds"
    elif risk_score >= 70:
        crack_time = "minutes"
    elif risk_score >= 40:
        crack_time = "hours to days"
    else:
        crack_time = "years"

    return {
        "risk_score": risk_score,
        "entropy": entropy,
        "crack_time": crack_time
    }
