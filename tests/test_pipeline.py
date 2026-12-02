
from app.pipeline import run_optimization_pipeline


if __name__ == "__main__":
    result = run_optimization_pipeline("examples/sum.c")

    print("\n========== FINAL PIPELINE RESULT ==========")
    print("Status:", result["status"])
    print("Selected source:", result["source"])
    print("Risk level:", result["risk"]["risk_level"])
    print("Risk score:", result["risk"]["risk_score"])
