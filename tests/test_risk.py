from app.risk.analyzer import analyze_transformation

tests = {
    "Low Risk": (
        "int add(int a,int b){return a+b;}",
        "int add(int a,int b){return a+b;}"
    ),

    "Medium Risk": (
        "int calculate(int a,int b){return a+b;}",
        "int calculate(int a,int b){if(a>0)return a+b; return b;}"
    ),

    "High Risk": (
        "int sum(int *arr,int n){int s=0; for(int i=0;i<n;i++) s+=arr[i]; return s;}",
        "int sum(int arr[],int n){int s=0; while(n>0){s+=arr[n-1]; n--;} return s;}"
    )
}

for name, (original, optimized) in tests.items():
    result = analyze_transformation(original, optimized)

    print("\n", name)
    print("Score:", result["risk_score"])
    print("Classification:", result["risk_level"])
    print("Changes:", result["detected_changes"])
