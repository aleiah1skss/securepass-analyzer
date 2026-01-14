from src.analyzer import analyze_password

def test_weak_password():
    result = analyze_password("password")
    assert "Dictionary attack" in result
    assert "High Risk" in result
