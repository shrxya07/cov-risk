
import subprocess
from pathlib import Path


CLANG = "clang"
ARTIFACTS = Path("artifacts")
ARTIFACTS.mkdir(exist_ok=True)


def compile_program(source_file, output_name):
    source_file = Path(source_file)
    output_file = ARTIFACTS / output_name

    if not source_file.exists():
        return {
            "success": False,
            "message": f"Source file not found: {source_file}",
            "executable": None,
            "errors": ""
        }

    command = [
        CLANG,
        "-O0",
        str(source_file),
        "-o",
        str(output_file)
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=60
        )

        return {
            "success": result.returncode == 0,
            "message": (
                "Compilation successful"
                if result.returncode == 0
                else "Compilation failed"
            ),
            "executable": (
                str(output_file) if result.returncode == 0 else None
            ),
            "errors": result.stderr
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "message": "Compilation timed out",
            "executable": None,
            "errors": ""
        }

    except FileNotFoundError:
        return {
            "success": False,
            "message": "Clang compiler not found",
            "executable": None,
            "errors": ""
        }


if __name__ == "__main__":
    result = compile_program(
        "examples/sum.c",
        "sum_original.exe"
    )

    print("Compilation:", result["message"])
    print("Success:", result["success"])
    print("Executable:", result["executable"])

    if result["errors"]:
        print(result["errors"])
