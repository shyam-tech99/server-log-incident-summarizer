cd .\ai35_fixed# Test Log — AI-35 Server Log Incident Summarizer

**Environment:** Python with pandas.  
**Command:** `python -m unittest discover -s tests -v`  
**Latest result:** 11 tests passed.

| # | Test scenario | Expected result | Result |
|---|---|---|---|
| 1 | Valid CSV with all six required columns | Rows load and timestamps parse | PASS |
| 2 | Empty CSV/dataframe | Clear validation error | PASS |
| 3 | CSV missing `message` column | Missing-column error | PASS |
| 4 | Invalid timestamp values | Invalid rows removed; error if none remain | PASS |
| 5 | Message containing IPv4, email and token | Sensitive patterns masked | PASS |
| 6 | Repeated similar error messages | Messages grouped and counted | PASS |
| 7 | Dataset with no ERROR rows | No error spikes returned | PASS |
| 8 | Concentrated error burst | At least one spike window flagged | PASS |
| 9 | More than 20 ERROR rows | AI context contains no more than 20 sampled lines | PASS |
| 10 | Prompt safety requirements | HYPOTHESES and limitations instructions included | PASS |
| 11 | Included sample CSV | File exists and passes schema validation | PASS |

## Manual checks still required

- Open the Streamlit UI and verify sample loading, preview, metrics, chart and report download.
- Configure your own `GROQ_API_KEY` and test a live report generation request.
- Deploy/reboot the Streamlit Cloud app and verify the live URL.
- Capture screenshots of the actual successful checks for the portfolio.

**Important:** Automated tests do not verify a live Groq response or deployed application. Do not mark those manual checks complete until you perform them.
