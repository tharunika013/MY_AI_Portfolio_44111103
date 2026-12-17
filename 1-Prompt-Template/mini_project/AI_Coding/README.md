# AI Coding – Student Performance Insight Assistant

## 1. Project Overview

The Student Performance Insight Assistant is developed using Python, Streamlit, Pandas and Groq AI. It analyzes student marks, identifies weak subjects and generates personalized study recommendations.

## 2. AI Coding

AI assistance was used to develop and improve the Python application, including CSV processing, student performance analysis, data visualization and AI-powered recommendations.

## 3. Bug Identification

**Bug:** Incorrect calculation of total marks when CSV mark columns contain text instead of numeric values.



**Original Code:**
```
df["total_marks"] = (
    df["internal_marks"] + df["external_marks"]
)
```

**Problem:**



If the marks columns contain text values, Python may combine them as strings instead of performing numerical addition. This can produce incorrect results or cause errors in later calculations.

## 4. Bug Fix

**Corrected Code:**
```
df["internal_marks"] = pd.to_numeric(
    df["internal_marks"], errors="coerce"
)

df["external_marks"] = pd.to_numeric(
    df["external_marks"], errors="coerce"
)

if df[["internal_marks", "external_marks"]].isna().any().any():
    st.error("Please check the marks columns for invalid or missing values.")
    st.stop()

df["total_marks"] = (
    df["internal_marks"] + df["external_marks"]
)
```

## 5. Explanation of the Fix

- Converts internal marks into numeric values.
- Converts external marks into numeric values.
- Identifies missing or invalid marks.
- Stops processing if invalid values are found.
- Calculates total marks correctly.

## 6. Result

The corrected code improves CSV data validation and helps prevent incorrect student performance calculations.

## 7. Conclusion

AI coding assistance helped identify a potential data-processing issue and improve the reliability of the Student Performance Insight Assistant.
