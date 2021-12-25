# Product Requirements Document (PRD)

**Project Title:** Day 063 - Semantic Column Matcher
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Data Engineers, DBAs.

## 1. Executive Summary & Objective
When migrating databases or merging two datasets from different systems (e.g., Salesforce and Hubspot), column names rarely match (`DOB` vs `BirthDate`, `Cust_ID` vs `ClientNum`). The "Semantic Column Matcher" uses AI to auto-generate a mapping dictionary between two dataframes by looking at both the column names and a sample of the data.

## 2. Core Features & Capabilities
- **Dual-Data Inspection:** Analyzes the first 5 rows of `df1` and `df2` to infer context.
- **Auto-Mapping:** Outputs a Python dictionary `{'df1_col': 'df2_col'}`.
- **Auto-Rename:** Optionally applies `.rename(columns=mapping)` to unify the dataframes.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Procedural matching script.
- **Argument Parsing:** `click`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_063_Semantic_Column_Matcher/
├── Day_063_Semantic_Column_Matcher_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── sample_extractor.py
│   └── mapper_ai.py
└── tests/
    ├── __init__.py
    └── test_mapping.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Data Migration" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup semantic column matcher`.
  - **Commit 2:** Message: `Implement data sampling logic`.
  - **Commit 3:** Message: `Add LLM mapping and pandas rename utility`.

## 5. Security & Edge Cases
- **Ambiguous Columns:** `ID` could map to `Transaction_ID` or `User_ID`. The AI must flag uncertain mappings for manual human review.
