
def select_verification_strategy(risk_level):

    strategies = {
        "LOW": {
            "checks": [
                "syntax_check",
                "compilation",
                "differential_execution"
            ],
            "intensity": "BASIC",
            "test_count": 3
        },

        "MEDIUM": {
            "checks": [
                "syntax_check",
                "compilation",
                "differential_execution",
                "boundary_testing"
            ],
            "intensity": "STANDARD",
            "test_count": 10
        },

        "HIGH": {
            "checks": [
                "syntax_check",
                "compilation",
                "differential_execution",
                "boundary_testing",
                "stress_testing"
            ],
            "intensity": "STRICT",
            "test_count": 25
        }
    }

    risk_level = risk_level.upper()

    if risk_level not in strategies:
        raise ValueError(f"Unknown risk level: {risk_level}")

    return strategies[risk_level]
