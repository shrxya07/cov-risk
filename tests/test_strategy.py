from app.verification.strategy import select_verification_strategy


def test_low_risk():
    strategy = select_verification_strategy("LOW")
    assert strategy["intensity"] == "BASIC"
    assert "syntax_check" in strategy["checks"]
    assert "compilation" in strategy["checks"]
    assert strategy["test_count"] == 3
    print("LOW risk: PASSED")


def test_medium_risk():
    strategy = select_verification_strategy("MEDIUM")
    assert strategy["intensity"] == "STANDARD"
    assert "differential_execution" in strategy["checks"]
    assert "boundary_testing" in strategy["checks"]
    assert strategy["test_count"] == 10
    print("MEDIUM risk: PASSED")


def test_high_risk():
    strategy = select_verification_strategy("HIGH")
    assert strategy["intensity"] == "STRICT"
    assert "boundary_testing" in strategy["checks"]
    assert "stress_testing" in strategy["checks"]
    assert strategy["test_count"] == 25
    print("HIGH risk: PASSED")