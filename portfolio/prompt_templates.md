# Generative AI Portfolio — 5 Prompt Templates

**Project:** AI-35 Server Log Incident Summarizer  
**Student:** G Shyam Sunder Reddy  
**Department:** Electronics and Communication Engineering (ECE)

These five examples demonstrate how prompt engineering improves AI responses. The scores are self-assessment ratings, not measured benchmark results.

## 1. Server Incident Summary

**Before prompt:**
> Summarize these server logs.

**Example before output:**
> There are several errors in the server. The system may have problems.

**Improved prompt:**
> Analyze the supplied server log statistics, error counts, spike windows and redacted log messages. Prepare an incident report with incident summary, affected services, customer impact, evidence, possible causes, recommended actions and unknown information. Separate facts from assumptions. Never invent a root cause.

**Example after output:**
> The application experienced multiple payment gateway timeout errors. Database connection timeouts and authentication service failures were also observed. The exact root cause is not confirmed. The team should investigate database connectivity, payment gateway availability and authentication service logs.

**Self-assessment scores:**
- Before: 3/10
- After: 9/10

**Improvement:** The improved prompt produces a structured report and avoids unsupported conclusions.

## 2. Python Bug Explanation

**Before prompt:**
> Fix my Python code.

**Example before output:**
> Check your syntax and correct the error.

**Improved prompt:**
> Inspect the supplied Python function. Identify the exact failing line, explain the reason for the error, provide the smallest safe correction, and include one test that reproduces the bug and another test that verifies the correction. Do not modify unrelated code.

**Example after output:**
> The function fails because it attempts to access an element outside the available list range. Check the list length before accessing the element. Add tests for an empty list and a normal list.

**Self-assessment scores:**
- Before: 2/10
- After: 9/10

**Improvement:** The improved prompt requests the error reason, correction and testing steps.

## 3. CSV Data Explanation

**Before prompt:**
> Explain this CSV file.

**Example before output:**
> This file contains server log information.

**Improved prompt:**
> Analyze the supplied CSV file. Explain its column names, data types, missing values and three useful observations. Identify invalid timestamps, missing service names and incorrect status codes. Use only the supplied data and do not invent information.

**Example after output:**
> The CSV contains timestamp, service, level, status_code, response_ms and message columns. These fields can be used to identify application errors, service activity and response-time problems. Missing values and invalid timestamps should be checked before analysis.

**Self-assessment scores:**
- Before: 3/10
- After: 8/10

**Improvement:** The improved prompt gives a clear analysis structure and requests validation checks.

## 4. Professional Email

**Before prompt:**
> Write an email about my project.

**Example before output:**
> Hello Sir, my project is completed. Thank you.

**Improved prompt:**
> Write a concise and professional email to a faculty mentor about the AI-35 Server Log Incident Summarizer project. Include completed work, current progress, remaining issues and next steps. Request feedback politely. Use only the information provided and do not invent achievements or dates.

**Example after output:**
> Subject: Project Progress Update – AI-35
>
> Dear Sir,
>
> I am writing to share an update on my Server Log Incident Summarizer project. The Python application and GitHub repository have been prepared. I am currently working on testing the AI summarization feature and completing the portfolio documentation.
>
> Kindly review my progress and provide your suggestions.
>
> Thank you.

**Self-assessment scores:**
- Before: 3/10
- After: 9/10

**Improvement:** The improved prompt produces a professional email with a clear purpose and polite request.

## 5. Presentation Outline

**Before prompt:**
> Give me PPT points for my project.

**Example before output:**
> Introduction, project, conclusion.

**Improved prompt:**
> Create a six-slide presentation outline for the AI-35 Server Log Incident Summarizer. Include project introduction, problem statement, objectives, system architecture and workflow, implementation and testing, limitations and future improvements. Use simple English and short student-friendly bullet points. Do not invent test results.

**Example after output:**

**Slide 1 – Project Introduction**
- Server Log Incident Summarizer
- AI-based incident analysis
- Python application

**Slide 2 – Problem Statement**
- Large volumes of server logs
- Difficult manual error identification
- Time-consuming incident analysis

**Slide 3 – Objectives**
- Analyze server logs
- Identify common errors
- Detect error spikes
- Generate incident reports

**Slide 4 – System Architecture**
- CSV file upload
- Python and Pandas processing
- Error grouping
- Groq API integration
- Incident report generation

**Slide 5 – Implementation and Testing**
- Streamlit user interface
- CSV validation
- Error analysis
- Automated testing
- Live AI testing

**Slide 6 – Limitations and Future Work**
- AI output needs verification
- Sensitive-data masking is not perfect
- Improve detection accuracy
- Add more log formats

**Self-assessment scores:**
- Before: 3/10
- After: 9/10

**Improvement:** The improved prompt creates an organized presentation with clear slide topics.

---

## Overall Learning Outcome

Through these five prompt templates, I learned that clear instructions, context, constraints and expected output formats improve the usefulness of AI responses.

**Note:** Before-and-after outputs are illustrative examples. Scores are self-assessments, not results from a controlled experiment. Actual test results should be added after running the prompts.