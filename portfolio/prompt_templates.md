# Generative AI Portfolio — 5 Prompt Templates

The before/after examples below are illustrative prompt-quality comparisons, not measured benchmark results. Scores are self-assessment ratings out of 10 for clarity, constraints, and usefulness; replace them with results from your own tests.

## 1. Server incident summary
**Before:** Summarize these logs.

**After:** Analyze only the supplied aggregate counts, spike windows, and redacted sample log lines. Separate observed evidence from hypotheses. Do not invent a root cause. Include impact, UTC time range, affected services, next actions, and unknowns. If evidence is insufficient, say so.

**Self-assessment:** Before 3/10; after 9/10.

## 2. Python bug explanation
**Before:** Fix my Python code.

**After:** Inspect the supplied Python function. Identify the exact failing line and explain why it fails. Provide the smallest safe correction, a test that reproduces the issue, and a test that verifies the fix. Do not rewrite unrelated code.

**Self-assessment:** Before 2/10; after 9/10.

## 3. CSV data explanation
**Before:** Explain this CSV.

**After:** Using only the provided CSV columns and sample rows, describe the schema, missing values, data types, and three useful observations. Do not infer facts not represented in the data. Suggest validation checks before analysis.

**Self-assessment:** Before 3/10; after 8/10.

## 4. Professional email
**Before:** Write an email about project status.

**After:** Draft a concise, professional project-status email for a faculty mentor. Include completed work, current blockers, next steps, and a polite request for feedback. Use only the facts I provide; use placeholders for missing dates or names.

**Self-assessment:** Before 3/10; after 9/10.

## 5. Presentation outline
**Before:** Make PPT points for my project.

**After:** Create a 6-slide presentation outline for the Server Log Incident Summarizer: problem, objective, architecture/workflow, implementation, testing/results, limitations and future work. Use short student-friendly bullets and do not invent test results.

**Self-assessment:** Before 3/10; after 9/10.
