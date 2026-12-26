# Project Reflection — AI-35 Server Log Incident Summarizer

Working on this project helped me understand how a small Generative AI application can support a practical DevOps workflow. I learned to use Python and Pandas to validate CSV files, calculate error statistics, group similar messages and identify unusual time windows. I also learned how Streamlit can turn Python functions into an interactive application and how an API connects an application to a language model.

One important lesson was that an AI response should not be treated as a confirmed root cause. The application therefore separates calculated evidence from possible explanations and labels causes as hypotheses. I also learned that privacy needs attention before sending log information to an external service, so the application masks common sensitive patterns and limits the number of sample lines.

The main challenge was ensuring that the repository contains every file the application expects, including a sample input dataset, prompts and tests. I addressed this by organizing the project into clear folders and adding a synthetic dataset. The remaining work is to test the live Groq integration with my own API key and verify the deployed application.

In the future, I would improve the project by adding more robust secret detection, configurable time windows, monitoring integrations and more advanced anomaly detection. I would also compare AI-generated summaries against manually reviewed incidents to evaluate their accuracy.

**Skills learned:** Python, Pandas, Streamlit, CSV validation, regular expressions, API integration, prompt design, automated testing, Git/GitHub and responsible AI practices.
