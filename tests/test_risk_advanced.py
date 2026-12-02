
from app.risk.analyzer import analyze_transformation


tests = {
    "Variable Rename": (
        "int sum(int arr[], int n) { int s=0; for(int i=0; i<n; i++) s+=arr[i]; return s; }",
        "int sum(int arr[], int n) { int s=0; for(int j=0; j<n; j++) s+=arr[j]; return s; }"
    ),

    "Loop Boundary Change": (
        "int sum(int arr[], int n) { int s=0; for(int i=0; i<n; i++) s+=arr[i]; return s; }",
        "int sum(int arr[], int n) { int s=0; for(int i=0; i<n-1; i++) s+=arr[i]; return s; }"
    ),

    "Array Index Change": (
        "int sum(int arr[], int n) { int s=0; for(int i=0; i<n; i++) s+=arr[i]; return s; }",
        "int sum(int arr[], int n) { int s=0; for(int i=0; i<n; i++) s+=arr[i+1]; return s; }"
    )
}


for name, (original, optimized) in tests.items():
    result = analyze_transformation(original, optimized)

    print("\n", name)
    print("Score:", result["risk_score"])
    print("Classification:", result["risk_level"])
    print("Changes:", result["detected_changes"])
