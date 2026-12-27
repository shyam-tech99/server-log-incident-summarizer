# AI Coding and Bug-Fix Evidence

**Project:** AI-35 – Server Log Incident Summarizer  
**Student:** G Shyam Sunder Reddy  
**Department:** Electronics and Communication Engineering (ECE)

## 1. Introduction

AI-assisted coding was used during the development of the Server Log Incident Summarizer. AI helped identify programming issues, explain errors, suggest corrections and prepare test cases.

## 2. Bug 1 – Missing Sample Dataset

**Problem:**

The application displayed an error when trying to load the sample CSV file because the expected file was missing.

**AI-assisted diagnosis:**

The sample-data loading function depends on the file `data/server_logs.csv`. If the file is unavailable, the application cannot load the demonstration data.

**Correction:**

Create the `data` folder and add a synthetic CSV file named `server_logs.csv` with these columns:

- timestamp
- service
- level
- status_code
- response_ms
- message

**Expected result after correction:**

The sample-data button should load the CSV and display the data preview and analysis.

**Verification:** Run the application and test the sample-data button. Record the actual result.

## 3. Bug 2 – Invalid CSV Column

**Problem:**

A CSV file without a required column may cause an error during data processing.

**Incorrect code example:**

```python
def analyze_logs(df):
    return df["message"].value_counts()
```

This code can fail if the `message` column is missing.

**Corrected code example:**

```python
REQUIRED_COLUMNS = [
    "timestamp",
    "service",
    "level",
    "status_code",
    "response_ms",
    "message"
]

def validate_logs(df):
    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {missing}"
        )

    return df
```

**Explanation:**

The corrected function checks whether all required columns exist before processing the CSV. If a column is missing, it displays a clear error message.

**Expected output for a missing message column:**

```text
Missing required columns: ['message']
```

## 4. Bug 3 – Documentation and Model Mismatch

**Problem:**

The README described a different AI model from the model configured as the application's default.

**AI-assisted diagnosis:**

The documentation and application settings should use the same model name.

**Correction:**

Align the configured default model and README documentation with the model selected for the project. The model must also be available in the Groq account.

**Verification:**

Check the model shown in the application and test an actual API request.

## 5. Testing

The following test cases should be executed:

| Test case | Expected result |
|---|---|
| Valid CSV upload | CSV loads successfully |
| Missing message column | Clear validation error |
| Empty CSV | Appropriate error handling |
| Sample CSV loading | Sample data appears |
| Groq API request | AI response is generated with a valid key |

## 6. AI Tools Used

- ChatGPT – code explanation and debugging assistance.
- Python – application development.
- Pandas – CSV processing and analysis.
- Streamlit – application interface.
- Groq API – AI incident report generation.

## 7. Learning Outcomes

Through AI-assisted coding, I learned:

1. How to identify Python programming errors.
2. How to validate CSV files.
3. How to handle missing columns.
4. How to write and test corrected code.
5. How AI can support software development.
6. Why manual verification is important after using AI-generated suggestions.

## 8. Conclusion

AI-assisted coding helped me understand programming errors and improve the reliability of my Server Log Incident Summarizer. I learned that AI suggestions must be checked and tested before using them in an actual application.

**Evidence note:** Code examples and expected outputs are documented here. Add screenshots of actual successful tests before final submission.