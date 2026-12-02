
import re


def normalize(code):
    return re.sub(r"\s+", " ", code).strip()

def normalize_loop_variables(code):
    """
    Normalize simple for-loop induction variables so
    harmless renaming does not inflate risk scores.
    
    This is a heuristic for simple C for-loops.
    """

    code = normalize(code)

    declarations = re.findall(
        r"\bfor\s*\(\s*int\s+([a-zA-Z_]\w*)\s*=",
        code
    )

    for index, variable in enumerate(declarations):
        placeholder = f"__loopvar_{index}__"

        code = re.sub(
            rf"\b{re.escape(variable)}\b",
            placeholder,
            code
        )

    return code


def extract_features(code):
    code = normalize_loop_variables(code)

    # Extract loop types
    loop_types = re.findall(
        r"\b(for|while|do)\b",
        code
    )

    # Extract for-loop conditions
    for_conditions = re.findall(
        r"\bfor\s*\([^;]*;\s*([^;]*);[^)]*\)",
        code
    )

    # Extract while-loop conditions
    while_conditions = re.findall(
        r"\bwhile\s*\(([^)]*)\)",
        code
    )

    loop_conditions = for_conditions + while_conditions

    # Extract array names and index expressions
    array_accesses = re.findall(
        r"\b([a-zA-Z_]\w*)\s*\[\s*([^\]]+)\s*\]",
        code
    )

    # Extract control flow
    control_flow = re.findall(
        r"\b(if|else|switch|case)\b",
        code
    )

    # Extract arithmetic operators
    arithmetic = re.findall(
        r"(?<![=!<>])(?:\+\+|--|[+*/%\-])",
        code
    )

    return {
        "loops": loop_types,
        "loop_conditions": loop_conditions,
        "array_accesses": array_accesses,
        "control_flow": control_flow,
        "arithmetic": arithmetic
    }


def classify_risk(score):
    if score <= 1:
        return "LOW"
    elif score <= 4:
        return "MEDIUM"
    return "HIGH"


def analyze_transformation(original_code, optimized_code):

    original = extract_features(original_code)
    optimized = extract_features(optimized_code)

    score = 0
    changes = []

    # Loop structure changes
    if original["loops"] != optimized["loops"]:
        score += 3
        changes.append("Loop structure changes")

    # Loop boundary or condition changes
    if original["loop_conditions"] != optimized["loop_conditions"]:
        score += 2
        changes.append("Loop condition changes")

    # Array indexing changes
    if original["array_accesses"] != optimized["array_accesses"]:
        score += 4
        changes.append("Array indexing changes")

    # Control flow changes
    if original["control_flow"] != optimized["control_flow"]:
        score += 2
        changes.append("Control flow changes")

    # Arithmetic operation changes
    if original["arithmetic"] != optimized["arithmetic"]:
        score += 1
        changes.append("Arithmetic changes")

    return {
        "risk_score": score,
        "risk_level": classify_risk(score),
        "detected_changes": changes
    }
