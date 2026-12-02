# CoV-Risk: Risk-Aware Adaptive Verification Framework for LLM-Based Code Optimization

**A Compiler Design Project | Research-Inspired Implementation**

CoV-Risk is a risk-aware adaptive verification framework designed to make Large Language Model (LLM)-generated code optimizations safer and more reliable.

The framework integrates compiler-level analysis, risk assessment, LLM-based code optimization, and adaptive verification to identify potentially unsafe transformations and validate whether optimized code preserves the behavior of the original program.

Inspired by the 2026 IEEE/ACM CGO research paper *Compiler-Runtime Co-operative Chain of Verification for LLM-Based Code Optimization*, this project explores an adaptive verification strategy that allocates verification effort according to the risk associated with code transformations.

---

## Problem Statement

LLMs can generate optimized code that improves performance, but these transformations may introduce subtle correctness issues, including:

- Pointer and memory access errors.
- Incorrect loop transformations.
- Control-flow inconsistencies.
- Arithmetic and semantic changes.
- Unexpected runtime behavior.

Traditional compiler optimization pipelines do not necessarily provide a dedicated risk-aware verification mechanism for arbitrary LLM-generated transformations.

CoV-Risk addresses this challenge by introducing a risk assessment layer that determines the verification strategy required before accepting an optimized program.

## Key Objectives

- Develop an LLM-assisted code optimization pipeline.
- Analyze code transformations and quantify their potential risk.
- Implement adaptive verification based on transformation complexity.
- Validate optimized code against the original implementation.
- Provide fallback mechanisms when verification fails.
- Demonstrate the optimization and verification workflow through an interactive dashboard.

## System Architecture

The framework follows a modular pipeline:

1. **Input Processing:** Accepts C programs as input.
2. **Compiler Analysis:** Uses LLVM/Clang integration for compilation and compiler-level processing.
3. **Risk Analysis:** Identifies potentially risky code transformations and calculates a risk score.
4. **LLM Optimization:** Uses Ollama to generate optimized code.
5. **Adaptive Verification:** Selects verification strategies according to the calculated risk.
6. **Fallback Mechanism:** Rejects unsafe optimizations and retains the original implementation when validation fails.
7. **Dashboard:** Presents the analysis and verification workflow.

## Risk Assessment Mechanism

CoV-Risk uses a weighted risk-scoring approach to estimate the potential correctness risks introduced by code transformations.

| Transformation | Risk Weight |
|---|---:|
| Pointer-related changes | +3 |
| Memory-related changes | +3 |
| Control-flow changes | +2 |
| Loop transformations | +2 |
| Arithmetic changes | +1 |
| Simple substitutions | +0 |

The cumulative score determines the verification level.

### Adaptive Verification Levels

| Risk Level | Score | Verification Strategy |
|---|---:|---|
| Low | 0–2 | Basic verification and testing |
| Medium | 3–5 | Stronger checks with multiple inputs and output comparisons |
| High | 6+ | Enhanced differential, memory and runtime verification |

This allows the framework to allocate more verification effort to transformations that have a higher potential for introducing errors.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Source Language | C |
| Compiler Infrastructure | LLVM / Clang |
| LLM Integration | Ollama |
| LLM Model | Qwen 2.5 Coder 7B |
| Dashboard | Streamlit |
| API Communication | Python Requests |
| Testing | Pytest |
| Environment Management | Python Virtual Environment |

## Project Structure

```text
cov-risk/
│
├── app/
│   ├── compiler/
│   │   └── llvm_handler.py
│   │
│   ├── optimizer/
│   │   └── ollama_client.py
│   │
│   ├── risk/
│   │   ├── analyzer.py
│   │   ├── ast_analyzer.py
│   │   ├── combined_analyzer.py
│   │   └── verification_strategy.py
│   │
│   ├── verification/
│   │   ├── compiler.py
│   │   ├── engine.py
│   │   ├── fallback.py
│   │   ├── runtime_verifier.py
│   │   ├── strategy.py
│   │   ├── syntax_checker.py
│   │   └── test_generator.py
│   │
│   ├── ui/
│   │   └── dashboard.py
│   │
│   └── pipeline.py
│
├── examples/
│   ├── sum.c
│   ├── sum_buggy.c
│   └── sum_optimized.c
│
├── tests/
│   ├── test_engine.py
│   ├── test_pipeline.py
│   ├── test_risk.py
│   ├── test_risk_advanced.py
│   └── test_strategy.py
│
├── .gitignore
└── README.md
```

## Installation and Setup

### Prerequisites

- Python 3.10 or later
- LLVM / Clang
- Ollama
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/shrxya07/cov-risk.git
cd cov-risk
```

### 2. Create a Virtual Environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
pip install streamlit requests python-dotenv pytest
```

### 4. Set Up Ollama

Install Ollama and download the required model:

```bash
ollama pull qwen2.5-coder:7b
```

Ensure the Ollama service is running before using the optimization pipeline.

### 5. Verify LLVM Installation

```bash
clang --version
```

Ensure Clang is accessible through your system PATH.

## Running the Project

Launch the Streamlit dashboard:

```bash
streamlit run app/ui/dashboard.py
```

The dashboard provides an interface for interacting with the code analysis, optimization, and verification workflow.

## Running Tests

Execute the test suite using:

```bash
pytest tests/ -v
```

The tests cover:

- Risk assessment and scoring.
- Adaptive verification strategies.
- Verification engine functionality.
- Optimization pipeline behavior.
- Advanced risk analysis.

## Expected Workflow

```text
Original C Program
       |
       v
Compiler / Code Analysis
       |
       v
Risk Assessment
       |
       v
LLM-Based Optimization
       |
       v
Optimized Code
       |
       v
Adaptive Verification
       |
       +--------------------+
       |                    |
       v                    v
  Verification          Verification
    Passed                 Failed
       |                    |
       v                    v
 Accept Optimized       Fallback to
     Program           Original Code
       |                    |
       +---------+----------+
                 |
                 v
          Final Output
```

## Research Foundation

This project is inspired by:

**Compiler-Runtime Co-operative Chain of Verification for LLM-Based Code Optimization**

- Conference: IEEE/ACM International Symposium on Code Generation and Optimization (CGO), 2026.
- Research Area: Compiler Optimization, Program Verification, and Large Language Models.

The project explores a risk-aware extension of the cooperative verification concept by introducing weighted transformation analysis and adaptive verification strategies.

## Future Scope

- Integration with formal equivalence verification tools such as Alive2.
- More advanced AST-based transformation analysis.
- Fine-grained memory safety verification.
- Benchmarking against traditional LLVM optimization levels.
- Support for additional programming languages.
- Evaluation of optimization correctness and performance across larger benchmark suites.

## Authors

**Compiler Design Project**

Developed as an academic implementation exploring the intersection of compiler optimization, program verification, and Large Language Models.

**GitHub:** https://github.com/shrxya07/cov-risk

---

*CoV-Risk — Making LLM-based code optimization more reliable through risk-aware adaptive verification.*