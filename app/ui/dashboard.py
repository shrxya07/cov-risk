
import streamlit as st
from pathlib import Path

from app.pipeline import run_optimization_pipeline


st.set_page_config(
    page_title="Risk-Aware Adaptive Verification",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Risk-Aware Adaptive Verification")
st.caption(
    "LLM-based C optimization with risk assessment, "
    "adaptive verification and fallback."
)

DEFAULT_CODE = """#include <stdio.h>

int sum_array(int arr[], int n) {
    int sum = 0;

    for (int i = 0; i < n; i++) {
        sum += arr[i];
    }

    return sum;
}

int main() {
    int n;
    int arr[100];

    scanf("%d", &n);

    if (n < 1 || n > 100) {
        return 1;
    }

    for (int i = 0; i < n; i++) {
        scanf("%d", &arr[i]);
    }

    printf("%d\\n", sum_array(arr, n));

    return 0;
}
"""

st.subheader("Original C Program")

original_code = st.text_area(
    "Enter your C source code",
    value=DEFAULT_CODE,
    height=350
)

run_button = st.button(
    "Run Optimization & Verification",
    type="primary",
    use_container_width=True
)

if run_button:

    if not original_code.strip():
        st.error("Please enter a C program.")
        st.stop()

    source_path = Path("artifacts/user_input.c")
    source_path.parent.mkdir(exist_ok=True)
    source_path.write_text(original_code, encoding="utf-8")

    with st.spinner(
        "Optimizing code and performing adaptive verification..."
    ):
        try:
            result = run_optimization_pipeline(str(source_path))

            st.session_state["pipeline_result"] = result

        except Exception as error:
            st.error(f"Pipeline execution failed: {error}")
            st.stop()


if "pipeline_result" in st.session_state:

    result = st.session_state["pipeline_result"]

    risk = result["risk"]
    strategy = result["strategy"]
    verification = result["verification"]

    st.divider()
    st.header("Optimization Results")

    # Risk and verification metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Risk Level",
        risk["risk_level"]
    )

    col2.metric(
        "Combined Risk Score",
        risk["combined_score"]
    )

    col3.metric(
        "Verification Intensity",
        strategy["intensity"]
    )

    col4.metric(
        "Test Cases Executed",
        result["test_count"]
    )

    st.divider()

    # Final decision
    st.subheader("Verification Decision")

    if result["accepted"]:
        st.success("OPTIMIZATION ACCEPTED")
        st.write(
            "All generated differential tests passed. "
            "The optimized source was selected."
        )
    else:
        st.error("OPTIMIZATION REJECTED — FALLBACK TO ORIGINAL")
        st.write(
            "Verification did not pass. "
            "The original source was retained."
        )

    st.write("**Final selected source:**", result["final_source"])

    # Risk analysis
    st.divider()
    st.subheader("Risk Analysis")

    st.write("**Regex score:**", risk["regex_score"])
    st.write("**AST score:**", risk["ast_score"])
    st.write("**Combined score:**", risk["combined_score"])

    st.write("**Detected changes:**")

    if risk["detected_changes"]:
        for change in risk["detected_changes"]:
            st.write(f"- {change}")
    else:
        st.write("No structural changes detected.")

    # Strategy
    st.divider()
    st.subheader("Adaptive Verification Strategy")

    st.write("**Selected checks:**")

    for check in strategy["checks"]:
        st.write(f"- {check}")

    st.write("**Generated test cases:**", result["test_count"])

    # Differential testing
    st.divider()
    st.subheader("Differential Verification")

    st.write("**Status:**", verification["status"])
    st.write(verification.get("message", ""))

    if verification.get("results"):
        st.dataframe(
            verification["results"],
            use_container_width=True,
            hide_index=True
        )

    if verification.get("details"):
        st.error(verification["details"])

    if verification.get("original_output") is not None:
        col1, col2 = st.columns(2)

        with col1:
            st.write("Original output")
            st.code(verification["original_output"])

        with col2:
            st.write("Optimized output")
            st.code(verification["optimized_output"])

    # Source code comparison
    st.divider()
    st.subheader("Source Code Comparison")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Original Program**")
        st.code(result["original_code"], language="c")

    with col2:
        st.markdown("**Optimized Program**")
        st.code(result["optimized_code"], language="c")

    st.caption(
        "Note: Differential testing checks output agreement "
        "for the generated inputs. It is not a formal proof "
        "of program equivalence."
    )
