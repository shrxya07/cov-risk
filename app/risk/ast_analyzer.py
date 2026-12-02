
import json
from pathlib import Path


def inspect_nodes(node, depth=0):
    print("  " * depth + node.get("kind", "Unknown"))

    for child in node.get("inner", []):
        inspect_nodes(child, depth + 1)


def extract_ast_features(node):
    features = {
        "loops": 0,
        "array_accesses": 0,
        "conditionals": 0,
        "arithmetic": 0,
        "assignments": 0,
        "pointer_operations": 0,
        "operators": []
    }

    def visit(current):
        kind = current.get("kind", "")

        if kind in (
            "BinaryOperator",
            "CompoundAssignOperator",
            "UnaryOperator"
        ):
            opcode = current.get("opcode")
            if opcode:
                features["operators"].append(opcode)

        if kind in ("ForStmt", "WhileStmt", "DoStmt"):
            features["loops"] += 1

        elif kind == "ArraySubscriptExpr":
            features["array_accesses"] += 1

        elif kind in ("IfStmt", "SwitchStmt"):
            features["conditionals"] += 1

        elif kind == "BinaryOperator":
            if current.get("opcode") in ("+", "-", "*", "/", "%"):
                features["arithmetic"] += 1

        elif kind == "CompoundAssignOperator":
            features["assignments"] += 1
            if current.get("opcode") in ("+=", "-=", "*=", "/=", "%="):
                features["arithmetic"] += 1

        elif kind == "UnaryOperator":
            if current.get("opcode") in ("*", "&"):
                features["pointer_operations"] += 1

        for child in current.get("inner", []):
            visit(child)

    visit(node)
    return features


def analyze_ast_file(ast_file):
    with open(ast_file, "r", encoding="utf-16") as file:
        ast = json.load(file)

    return extract_ast_features(ast)
def compare_ast_files(original_file, optimized_file):
    original = analyze_ast_file(original_file)
    optimized = analyze_ast_file(optimized_file)

    differences = {}

    for feature in original:
        if original[feature] != optimized[feature]:
            differences[feature] = {
                "original": original[feature],
                "optimized": optimized[feature]
            }

    return differences
def classify_ast_changes(differences):
    changes = []

    operator_diff = differences.get("operators")

    if operator_diff:
        original = operator_diff["original"]
        optimized = operator_diff["optimized"]

        if original != optimized:
            changes.append("AST operator changes")

    for feature in (
        "loops",
        "array_accesses",
        "conditionals",
        "arithmetic",
        "assignments",
        "pointer_operations"
    ):
        if feature in differences:
            changes.append(f"AST {feature} changes")

    return changes
if __name__ == "__main__":
    differences = compare_ast_files(
        "artifacts/sum_ast.json",
        "artifacts/sum_ast_modified.json"
    )

    changes = classify_ast_changes(differences)

    print("AST Differences:", differences)
    print("Classified Changes:", changes)