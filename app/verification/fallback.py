
from pathlib import Path


def select_program(
    verification_result,
    original_executable,
    optimized_executable
):
    original = Path(original_executable)
    optimized = Path(optimized_executable)

    # Original executable must always be available for fallback
    if not original.exists():
        raise FileNotFoundError(
            f"Original executable not found: {original}"
        )

    # Accept optimization only if verification passed
    if verification_result.get("success", False):
        if not optimized.exists():
            raise FileNotFoundError(
                f"Optimized executable not found: {optimized}"
            )

        return {
            "accepted": True,
            "selected_program": str(optimized),
            "decision": "OPTIMIZED_PROGRAM_ACCEPTED",
            "reason": "All runtime verification tests passed."
        }

    # Reject optimization and fall back to original
    return {
        "accepted": False,
        "selected_program": str(original),
        "decision": "FALLBACK_TO_ORIGINAL",
        "reason": "Verification failed. Original program retained."
    }
