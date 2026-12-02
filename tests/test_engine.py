
from app.verification.engine import compare_programs


result = compare_programs(
    "examples/sum.c",
    "examples/sum_optimized.c"
)

print("\nDifferential Verification Result")
print("--------------------------------")
print("Status:", result["status"])
print("Message:", result["message"])

if result["status"] == "PASS":
    print("Original output:", result["original_output"])
    print("Optimized output:", result["optimized_output"])

elif "details" in result:
    print("Details:", result["details"])
