import subprocess
from pathlib import Path

def compile_program(source_file, output_file):
    command = [
        "clang",
        source_file,
        "-o",
        output_file,
        "-Wl,/subsystem:console"
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True
    )

    return {
        "success": result.returncode == 0,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "executable": output_file if result.returncode == 0 else None
    }


def execute_program(executable, input_data=""):
    try:
        result = subprocess.run(
            [str(Path(executable).resolve())],
            input=input_data,
            capture_output=True,
            text=True,
            timeout=10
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
            "error": "Execution timed out",
            "return_code": -1
        }



def compare_programs(original_file, optimized_file, test_cases=None):
    if test_cases is None:
        test_cases = [
            "5\n1 2 3 4 5\n",
            "3\n10 20 30\n",
            "1\n100\n"
        ]

    artifacts = Path("artifacts")
    artifacts.mkdir(exist_ok=True)

    original_exe = artifacts / "original.exe"
    optimized_exe = artifacts / "optimized.exe"

    # Compile original program
    original_compile = compile_program(
        original_file, str(original_exe)
    )

    if not original_compile["success"]:
        return {
            "status": "ERROR",
            "message": "Original compilation failed",
            "details": original_compile["stderr"]
        }

    # Compile optimized program
    optimized_compile = compile_program(
        optimized_file, str(optimized_exe)
    )

    if not optimized_compile["success"]:
        return {
            "status": "REJECT",
            "message": "Optimized compilation failed",
            "details": optimized_compile["stderr"]
        }

    results = []

    # Execute both programs using identical inputs
    for index, test_input in enumerate(test_cases, start=1):
        original_result = execute_program(
            original_exe, test_input
        )

        optimized_result = execute_program(
            optimized_exe, test_input
        )

        if not original_result["success"]:
            return {
                "status": "REJECT",
                "message": f"Original failed on test case {index}"
            }

        if not optimized_result["success"]:
            return {
                "status": "REJECT",
                "message": f"Optimized program failed on test case {index}"
            }

        if (
            original_result["output"] != optimized_result["output"]
            or original_result["return_code"] != optimized_result["return_code"]
        ):
            return {
                "status": "REJECT",
                "message": f"Output mismatch on test case {index}",
                "original_output": original_result["output"],
                "optimized_output": optimized_result["output"]
            }

        results.append({
            "test_case": index,
            "output": original_result["output"],
            "status": "PASS"
        })

    return {
        "status": "PASS",
        "message": "All test cases passed",
        "total_tests": len(test_cases),
        "results": results
    }

