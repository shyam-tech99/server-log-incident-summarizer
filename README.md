# Server Log Incident Summarizer (AI-35)

A Streamlit application that reads application logs from CSV, calculates error statistics and 15-minute service-level spikes with pandas, masks sensitive values, and uses the Groq API to draft an incident report.

## 1. Problem statement

DevOps/on-call teams may need to inspect large volumes of application logs during an outage. This tool groups similar error messages, highlights unusual error-volume windows, and prepares a concise report for investigation.

## 2. Dataset

- File: `data/server_logs.csv` (360 synthetic rows)
- Columns: `timestamp`, `service`, `level`, `status_code`, `response_ms`, `message`
- Source: synthetically generated for this assignment; it does not contain real user or production logs.
- With the default 2× threshold, the included sample data produces 3 payments spike windows: 10:00, 10:15 and 10:30 UTC on 2026-12-18.
- Upload another CSV with the same six required columns through the app.

## 3. Features

1. CSV upload, schema validation and data preview.
2. Pandas metrics: total rows, ERROR rows and distinct services.
3. Similar ERROR message grouping after normalizing variable numbers and masking sensitive values.
4. Per-service 15-minute ERROR counts and potential spike detection. The baseline includes every 15-minute window across the full uploaded-log time range, including zero-error windows. The default threshold flags a bucket with at least two errors when its count is at least 2× that service's mean bucket count and greater than the mean. This is a heuristic, not proof of an incident.
5. Groq-generated incident summary, hypotheses and next actions.
6. Markdown report preview and download.

## 4. AI workflow and prompt

1. Read and validate the uploaded CSV.
2. Calculate counts, grouped patterns and spikes with pandas (not the LLM).
3. Select at most 20 ERROR rows and mask IPv4 addresses, email addresses and common token/API-key patterns with regular expressions.
4. Send only the grouped aggregate summary, detected spike summary and those redacted sample lines to Groq.
5. Display the AI response with analysis metadata in a downloadable Markdown report.

The prompt is stored in `prompts/incident_summary.md` and implemented in `make_prompt()` in `app.py`. The model is `llama-3.3-70b-versatile` by default; the model name can be changed in the sidebar if available to the account.

**Privacy rule:** Never upload real personal, confidential or production data for this assignment. Do not commit `.env` or Streamlit secrets. Masking is a best-effort regex control, not a guarantee that every secret format is detected.

## 5. Run locally (Windows)

Open Command Prompt or the VS Code terminal in this project folder:

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`, then replace the placeholder with your own Groq API key:

```env
GROQ_API_KEY=your_real_key_here
```

Run the app:

```bash
streamlit run app.py
```

Open the local URL printed in the terminal (normally `http://localhost:8501`). You can upload `data/server_logs.csv` or click **Load included sample CSV**.

## 6. Run tests

```bash
python -m unittest discover -s tests -v
```

The ten automated checks are recorded in `test-log.md`.

## 7. GitHub repository

1. Create a new empty GitHub repository.
2. In the terminal, from this project folder, run:

```bash
git init
git add app.py requirements.txt README.md .gitignore .env.example data prompts tests test-log.md
git commit -m "Build server log incident summarizer"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own repository URL. Make further meaningful commits after testing or changing the prompt. Never add `.env` or a real API key.

## 8. Streamlit Community Cloud deployment

1. Push the project to GitHub.
2. Sign in at https://share.streamlit.io/ and create a new app from the repository.
3. Set the main file path to `app.py`.
4. In the app's **Settings → Secrets**, add:

```toml
GROQ_API_KEY = "your_real_groq_api_key_here"
```

5. Save/reboot the app and test with `data/server_logs.csv`.
6. Paste the deployed URL here: **Live app link:** _Add your Streamlit Community Cloud URL after deployment._

Deployment and the live URL require your own GitHub and Streamlit accounts and your Groq API key; they cannot be completed from this project package.

## 9. Responsible AI and limitations

- Causes are hypotheses for engineers to investigate, not verified facts.
- Counts and spike calculations are performed by pandas.
- Maximum 20 sampled error lines are sent to the model; the full CSV is never sent.
- IP addresses, emails and common token patterns are masked before the API request, and the number masked is shown in the report.
- AI output may be incomplete or incorrect; verify it against monitoring, traces and deployment history.
- The spike rule uses a simple per-service average across the full uploaded-log time range. It may miss gradual changes or flag noisy services; it also requires at least two errors in a 15-minute bucket to avoid treating a single isolated error as a spike.
- Do not upload real personal or confidential data.

## 10. Prompt improvement and re-test

One prompt improvement was made: the prompt now explicitly instructs the model not to invent facts, to label possible causes as **HYPOTHESES**, and to include an **Unknowns and limitations** section. Re-test the AI output with your own Groq key and record whether the improvement helps in `test-log.md`. Automated tests validate the application logic; they do not prove the quality of a live model response.
