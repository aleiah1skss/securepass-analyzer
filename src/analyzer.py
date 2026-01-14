from .scorer import calculate_score
from .predictor import predict_vectors
from .reporter import generate_report

def analyze_password(password: str) -> str:
    score_data = calculate_score(password)
    vectors = predict_vectors(password)
    report = generate_report(password, score_data, vectors)
    return report
