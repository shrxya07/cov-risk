
import re
import shutil
import subprocess
from pathlib import Path

from app.optimizer.ollama_client import generate_code
from app.risk.combined_analyzer import analyze_combined
from app.verification.strategy import select_verification_strategy
from app.verification.test_generator import generate_test_cases
from app.verification.engine import compare_programs


ARTIFACTS = Path("artifacts")
ARTIFACTS.mkdir(exist_ok=True)


def generate_ast(source_file, ast_file):
    command = [
        "clang",
        "-Xclang", "-ast-dump=json",
        "-Xclang", "-ast-dump-filter=sum_array",
        "-fsyntax-only",
        str(source_file)
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=30
    )

    if result.returncode != 0 or not result.stdout.strip():
        raise RuntimeError(
            f"AST generation failed:\n{result.stderr}"
        )

    # Preserve UTF-16 because ast_analyzer.py reads UTF-16.
    Path(ast_file).write_text(
        result.stdout,
        encoding="utf-16"
    )


def optimize_source(source_file):
    source_path = Path(source_file)
    original_code = source_path.read_text(encoding="utf-8")

    prompt = f"""
You are an expert C compiler optimization assistant.

Optimize this C program.

Rules:
1. Preserve its exact functionality.
2. Keep the main function.
3. Preserve input/output behavior.
4. Do not introduce undefined behavior.
5. Return only complete C source code.
6. Do not include explanations or Markdown.

Original program:

{original_code}
"""

    generated_code = generate_code(prompt).strip()

    # Remove Markdown fences if present.
    generated_code = re.sub(
        r"^```(?:c)?\s*|\s*```$",
        "",
        generated_code,
        flags=re.IGNORECASE
    ).strip()

    optimized_path = ARTIFACTS / "optimized.c"
    optimized_path.write_text(
        generated_code,
        encoding="utf-8"
    )

    return original_code, generated_code, optimized_path


def run_optimization_pipeline(source_file):
    original_path = Path(source_file)

    # 1. Generate optimized source.
    original_code, optimized_code, optimized_path = optimize_source(
        original_path
    )

    # 2. Generate AST files.
    original_ast = ARTIFACTS / "original_ast.json"
    optimized_ast = ARTIFACTS / "optimized_ast.json"

    generate_ast(original_path, original_ast)
    generate_ast(optimized_path, optimized_ast)

    # 3. Combined regex + AST risk analysis.
    risk = analyze_combined(
        original_code,
        optimized_code,
        original_ast,
        optimized_ast
    )

    risk_level = risk["risk_level"]

    # 4. Select adaptive verification intensity.
    strategy = select_verification_strategy(risk_level)
    test_cases = generate_test_cases(risk_level)

    # 5. Differential verification.
    verification = compare_programs(
        str(original_path),
        str(optimized_path),
        test_cases
    )

    accepted = verification["status"] == "PASS"

    # 6. Select final source.
    if accepted:
        final_path = ARTIFACTS / "final.c"
        shutil.copy2(optimized_path, final_path)
        decision = "OPTIMIZATION ACCEPTED"
    else:
        final_path = ARTIFACTS / "final.c"
        shutil.copy2(original_path, final_path)
        decision = "FALLBACK TO ORIGINAL"

    return {
        "original_code": original_code,
        "optimized_code": optimized_code,
        "risk": risk,
        "strategy": strategy,
        "test_count": len(test_cases),
        "verification": verification,
        "accepted": accepted,
        "decision": decision,
        "final_source": str(final_path)
    }
