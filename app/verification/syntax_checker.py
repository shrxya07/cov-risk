
import subprocess
from pathlib import Path


CLANG = "clang"


def check_syntax(source_file):
    source_file = Path(source_file)

    if not source_file.exists():
        return {
            "success": False,
            "message": f"Source file not found: {source_file}",
            "errors": ""
        }

    command = [
        CLANG,
        "-fsyntax-only",
        str(source_file)
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=30
        )

        return {
            "success": result.returncode == 0,
            "message": (
                "Syntax check passed"
                if result.returncode == 0
                else "Syntax errors detected"
            ),
            "errors": result.stderr
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "message": "Syntax check timed out",
            "errors": ""
        }

    except FileNotFoundError:
        return {
            "success": False,
            "message": "Clang compiler not found",
            "errors": ""
        }


if __name__ == "__main__":
    result = check_syntax("examples/sum.c")

    print("Syntax Check:", result["message"])
    print("Success:", result["success"])

    if result["errors"]:
        print(result["errors"])
