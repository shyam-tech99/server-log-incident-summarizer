# AI-35 — Server Log Incident Summarizer

**Student Name:** G Shyam Sunder Reddy  
**Course / Department:** Electronics and Communication Engineering (ECE)  
**Skills Learned:** Python, Pandas, Streamlit, CSV validation, Regular Expressions, API Integration, Prompt Engineering, Automated Testing and Git/GitHub.

## Project Description

The Server Log Incident Summarizer is an AI-powered application that analyzes server logs and generates incident reports.

It uses Python and Pandas to identify errors, group similar messages, detect unusual error spikes and calculate statistics. The Groq API generates an incident summary with possible causes and recommended actions.

## Project Structure

```text
Server_Log_Incident_Summarizer/
│
├── app.py
├── requirements.txt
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

## Problem Statement

DevOps and on-call teams need to inspect large volumes of server logs during system failures. Finding errors manually takes time.

This project helps identify errors, detect unusual error patterns and generate a clear incident report.

## Dataset

- Dataset: `data/server_logs.csv`
- Type: Synthetic demonstration data.
- Required columns: timestamp, service, level, status_code, response_ms and message.
- Users can upload another CSV file with the same columns.

## Main Features

1. Upload server log CSV files.
2. Validate CSV columns and display data.
3. Calculate total logs, error counts and distinct services.
4. Group similar error messages.
5. Detect unusual error spikes in 15-minute windows.
6. Mask common sensitive information.
7. Generate incident summaries using the Groq API.
8. Display and download incident reports in Markdown format.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Log analysis |
| Streamlit | User interface |
| Groq API | AI incident summarization |
| Regular Expressions | Error grouping and sensitive-data masking |
| Git and GitHub | Version control |
| Unittest | Automated testing |

## Installation and Execution

### Step 1: Create a virtual environment

```bash
py -m venv .venv
```

### Step 2: Activate the environment

```bash
.venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API key

Copy `.env.example` to `.env` and add your Groq API key.

```env
GROQ_API_KEY=your_real_key_here
```

Never upload your actual API key to GitHub.

### Step 5: Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, normally:

`http://localhost:8501`

Upload a CSV file or use the included sample dataset.

## Automated Testing

Run the following command:

```bash
python -m unittest discover -s tests -v
```

This executes the automated tests.

## Deployment

The application can be deployed using Streamlit Community Cloud.

1. Push the project to GitHub.
2. Open https://share.streamlit.io/
3. Connect your GitHub repository.
4. Select `app.py` as the main file.
5. Add the Groq API key under App Settings → Secrets.

Example secret:

```toml
GROQ_API_KEY = "your_real_groq_api_key_here"
```

Save the settings and test the deployed application.

## Privacy and Responsible AI

- Use synthetic demonstration logs for testing.
- Mask common IP addresses, email addresses and API-key patterns.
- Sensitive-data masking is best-effort.
- AI-generated causes are hypotheses and must be verified.
- Do not upload confidential production information.

## Portfolio Evidence

The `portfolio/` folder contains supporting work:

1. Incident report.
2. Five prompt templates.
3. AI coding and bug-fix examples.
4. Productivity samples.
5. Project reflection.

Additional screenshots, before-and-after examples and measured scores should be included as evidence of completed work.

## Learning Outcomes

Through this project, I learned:

- How to analyze server logs using Python.
- How to work with CSV datasets using Pandas.
- How to develop a web application using Streamlit.
- How to integrate an AI API.
- How to identify and fix programming errors.
- How to test and manage projects using Git and GitHub.
- How to use prompt engineering for practical applications.
