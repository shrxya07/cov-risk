
def select_verification_strategy(risk_level):

    strategies = {
        "LOW": {
            "verification_steps": [
                "syntax_check",
                "compilation"
            ],
            "fallback_enabled": False
        },

        "MEDIUM": {
            "verification_steps": [
                "syntax_check",
                "compilation",
                "runtime_comparison"
            ],
            "fallback_enabled": True
        },

        "HIGH": {
            "verification_steps": [
                "syntax_check",
                "compilation",
                "runtime_comparison",
                "equivalence_check"
            ],
            "fallback_enabled": True
        }
    }

    risk_level = risk_level.upper()

    if risk_level not in strategies:
        raise ValueError(f"Unknown risk level: {risk_level}")

    return strategies[risk_level]
