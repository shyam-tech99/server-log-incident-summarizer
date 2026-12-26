# AI-35 — Server Log Incident Summarizer

**Student name:** [Enter your full name]  
**Course / Department:** [Enter your course and department]  
**Skills learned:** Python, Pandas, Streamlit, CSV validation, regular expressions, API integration, prompt engineering, automated testing and Git/GitHub.

A Streamlit application that reads application logs from CSV, calculates error statistics and 15-minute service-level spikes with Pandas, masks common sensitive values, and uses the Groq API to draft an incident report.

## Project structure

```text
.
├── app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
├── test-log.md
│
├── data/
│   └── server_logs.csv
│
├── prompts/
│   └── incident_summary.md
│
├── portfolio/
│   ├── incident_report.md
│   ├── prompt_templates.md
│   ├── ai_coding_and_bug_fix.md
│   ├── productivity_samples.md
│   └── reflection.md
│
└── tests/
    └── test_app.py
```

## Problem statement
DevOps/on-call teams may need to inspect large volumes of application logs during an outage. This tool groups similar error messages, highlights unusual error-volume windows, and prepares a concise report for investigation.

## Dataset
- File: `data/server_logs.csv` (synthetic demonstration data).
- Required columns: `timestamp`, `service`, `level`, `status_code`, `response_ms`, `message`.
- The dataset contains no real production logs or personal data.
- Upload another CSV with the same six columns through the app.

## Features
1. CSV upload, schema validation and data preview.
2. Pandas metrics: total rows, ERROR rows and distinct services.
3. Similar ERROR message grouping after normalizing variable numbers and masking sensitive values.
4. Per-service 15-minute ERROR counts and potential spike detection. The baseline includes every 15-minute window across the full uploaded-log time range, including zero-error windows. This is a heuristic, not proof of an incident.
5. Groq-generated incident summary, hypotheses and next actions.
6. Markdown report preview and download.

## Run locally on Windows

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
```

Open `.env` and replace the placeholder with your own Groq API key. Never share or commit the real key.

```env
GROQ_API_KEY=your_real_key_here
```

Start the app:

```bash
streamlit run app.py
```

Open the local URL shown in the terminal (normally `http://localhost:8501`). Upload a CSV or click **Load included sample CSV**.

## Run automated tests

```bash
python -m unittest discover -s tests -v
```

## Deploy on Streamlit Community Cloud
1. Push this project to your GitHub repository.
2. Create an app at https://share.streamlit.io/ and select the repository.
3. Set the main file path to `app.py`.
4. In **App settings → Secrets**, add:

```toml
GROQ_API_KEY = "your_real_groq_api_key_here"
```

5. Save/reboot and test the app using `data/server_logs.csv`.

Deployment, GitHub push and live API verification require your account access and your own API key.

## Privacy and responsible AI
- Do not upload real personal, confidential or production data for this assignment.
- The app sends at most 20 sampled ERROR lines, after masking common IPv4, email and token/API-key patterns.
- Masking is best-effort, not a guarantee that every secret format is detected.
- AI-suggested causes are hypotheses, not proven facts. Verify them against monitoring, traces and deployment history.
- Automated tests verify application logic; they do not prove live model response quality.

## Portfolio evidence
See `portfolio/` for five prompt templates, AI coding/bug-fix examples, productivity samples and a reflection. Replace placeholders and add your own screenshots and measured before/after scores before submitting.
