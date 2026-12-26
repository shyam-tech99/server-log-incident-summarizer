# Productivity Samples

## 1. Project summary
The Server Log Incident Summarizer is a Streamlit application for reviewing application logs stored in CSV format. Pandas validates the input, calculates error counts, groups similar error messages and detects unusual 15-minute error windows. Before sending context to the Groq model, the application masks common IP, email and token patterns and limits sampled error lines to 20. The model drafts an incident report with evidence, possible causes labelled as hypotheses, recommended actions and limitations. The application supports a Markdown report download. The generated analysis is decision support and must be checked against monitoring data and deployment history.

## 2. Professional email sample
**Subject:** Update on AI-35 Server Log Incident Summarizer

Dear [Faculty/Mentor Name],

I have completed the main Streamlit workflow for my AI-35 Server Log Incident Summarizer. The application validates CSV log files, calculates error statistics, groups repeated error messages and identifies potential 15-minute error spikes. I have also prepared a synthetic sample dataset and automated tests for the core analysis functions.

The remaining validation is to test report generation using my own Groq API key and verify the deployed Streamlit application. I will update the project repository after completing these checks.

Regards,
[Your Name]

## 3. Six-slide presentation outline
1. **Title:** AI-35 Server Log Incident Summarizer — student name, course and institution.
2. **Problem and objective:** Large log files are difficult to inspect quickly; aim to highlight patterns and prepare an investigation summary.
3. **System workflow:** CSV upload → validation → Pandas metrics/grouping/spike detection → sensitive-data masking → Groq API → report.
4. **Implementation:** Python, Streamlit, Pandas, Groq API, regular expressions and Markdown download.
5. **Testing and observations:** Show actual test output, sample dataset metrics and detected spike windows. Do not claim live AI success until tested with a valid key.
6. **Limitations and future work:** Heuristic spike detection, best-effort masking, model uncertainty; add monitoring integrations, richer anomaly detection and export formats.
