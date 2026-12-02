
import subprocess
from pathlib import Path


def run_program(executable, input_data, timeout=10):
    executable = Path(executable)

    if not executable.exists():
        return {
            "success": False,
            "output": "",
            "error": f"Executable not found: {executable}"
        }

    try:
        result = subprocess.run(
            [str(executable.resolve())],
            input=input_data,
            capture_output=True,
            text=True,
            timeout=timeout
        )

        return {
            "success": result.returncode == 0,
            "output": result.stdout.strip(),
            "error": result.stderr,
            "return_code": result.returncode
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "output": "",
            "error": "Program execution timed out"
        }


def compare_runtime(original_executable, optimized_executable, test_inputs):
    results = []

    for input_data in test_inputs:
        original = run_program(original_executable, input_data)
        optimized = run_program(optimized_executable, input_data)

        passed = (
            original["success"]
            and optimized["success"]
            and original["output"] == optimized["output"]
        )

        results.append({
            "input": input_data,
            "original_output": original["output"],
            "optimized_output": optimized["output"],
            "passed": passed,
            "original_error": original["error"],
            "optimized_error": optimized["error"]
        })

    return {
        "success": all(result["passed"] for result in results),
        "test_results": results
    }
