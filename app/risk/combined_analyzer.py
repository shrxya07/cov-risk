
from app.risk.analyzer import analyze_transformation
from app.risk.ast_analyzer import (
    compare_ast_files,
    classify_ast_changes
)
from app.risk.verification_strategy import (
    select_verification_strategy
)


def analyze_combined(
    original_code,
    optimized_code,
    original_ast,
    optimized_ast
):
    # 1. Source-level risk analysis
    regex_result = analyze_transformation(
        original_code,
        optimized_code
    )

    # 2. Compiler AST comparison
    ast_differences = compare_ast_files(
        original_ast,
        optimized_ast
    )

    ast_changes = classify_ast_changes(ast_differences)

    # 3. Combine detected changes
    combined_changes = (
        regex_result["detected_changes"] + ast_changes
    )

    # 4. Calculate risk scores
    regex_score = regex_result["risk_score"]
    ast_score = len(ast_changes)

    combined_score = regex_score + ast_score

    # 5. Classify combined risk
    if combined_score <= 1:
        risk_level = "LOW"
    elif combined_score <= 4:
        risk_level = "MEDIUM"
    else:
        risk_level = "HIGH"

    # 6. Select adaptive verification strategy
    verification_plan = select_verification_strategy(
        risk_level
    )

    return {
        "regex_score": regex_score,
        "ast_score": ast_score,
        "combined_score": combined_score,
        "risk_level": risk_level,
        "detected_changes": combined_changes,
        "ast_differences": ast_differences,
        "verification_plan": verification_plan
    }


if __name__ == "__main__":

    original = """
    int sum(int arr[], int n) {
        int s = 0;
        for(int i = 0; i < n; i++)
            s += arr[i];
        return s;
    }
    """

    optimized = """
    int sum(int arr[], int n) {
        int s = 0;
        for(int i = 0; i <= n; i++)
            s += arr[i];
        return s;
    }
    """

    result = analyze_combined(
        original,
        optimized,
        "artifacts/sum_ast.json",
        "artifacts/sum_ast_modified.json"
    )

    print("\n===== RISK ANALYSIS =====")

    print("Regex Score:", result["regex_score"])
    print("AST Score:", result["ast_score"])
    print("Combined Score:", result["combined_score"])
    print("Risk Level:", result["risk_level"])

    print("\nDetected Changes:")
    for change in result["detected_changes"]:
        print("-", change)

    print("\nAST Differences:")
    print(result["ast_differences"])

    print("\nAdaptive Verification Plan:")
    for step in result["verification_plan"]["verification_steps"]:
        print("-", step)

    print(
        "\nFallback Enabled:",
        result["verification_plan"]["fallback_enabled"]
    )
