# AI Coding and Bug-Fix Evidence

These are reproducible examples to document the AI-assisted coding workflow. Run the tests and replace the notes with your actual screenshots/results before submission.

## Example 1 — Missing sample dataset
- **Observed issue:** The application displayed a message asking for a CSV, but the repository did not contain `data/server_logs.csv`.
- **AI-assisted diagnosis:** The app's sample-data button depends on that exact file path.
- **Fix:** Add a synthetic CSV at `data/server_logs.csv` with all six required columns.
- **Verification:** Run the app and choose **Load included sample CSV**; confirm the preview, metrics and chart appear.

## Example 2 — Documentation/model mismatch
- **Observed issue:** README described `llama-3.3-70b-versatile`, while the app's sidebar default was `openai/gpt-oss-120b`.
- **Fix:** Align the app's default model with the README: `llama-3.3-70b-versatile`.
- **Verification:** Confirm the sidebar default and test a live Groq request with your own key. Model availability can change; choose a model enabled for your Groq account.

## Example 3 — CSV validation
- **Potential bug:** A CSV missing a required column could fail later during analysis.
- **Fix already present:** `validate_logs()` checks all six required columns and raises a clear `ValueError`.
- **Verification:** Run the automated test for a missing `message` column.
