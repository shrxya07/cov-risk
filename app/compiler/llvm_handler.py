import subprocess
from pathlib import Path

CLANG = "clang"
ARTIFACTS = Path("artifacts")
ARTIFACTS.mkdir(exist_ok=True)


def compile_c(source_file: str, output_file: str):
    command = [
        CLANG,
        "-O0",
        source_file,
        "-o",
        output_file
    ]

    return subprocess.run(
        command,
        capture_output=True,
        text=True
    )


def generate_llvm_ir(source_file: str, output_file: str):
    command = [
        CLANG,
        "-S",
        "-emit-llvm",
        "-O0",
        source_file,
        "-o",
        output_file
    ]

    return subprocess.run(
        command,
        capture_output=True,
        text=True
    )


def optimize_llvm_ir(source_file: str, output_file: str):
    command = [
        CLANG,
        "-S",
        "-emit-llvm",
        "-O3",
        source_file,
        "-o",
        output_file
    ]

    return subprocess.run(
        command,
        capture_output=True,
        text=True
    )
