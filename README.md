# CareerPath AI — Class 12 Capstone Project

A Python + Streamlit career guidance website.

## Features
- Subject-based career exploration
- Monthly salary estimates for India and abroad (INR-equivalent)
- Career importance, reasons to choose, advantages and challenges
- Education pathway and required skills
- Rule-based smart career matching assistant (no API key required)
- Side-by-side career comparison

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Upload `app.py`, `requirements.txt`, and `README.md` to the root of your GitHub repository on branch `main`.
2. Open https://share.streamlit.io/
3. Sign in with GitHub and select your repository.
4. Set **Branch** to `main`.
5. Set **Main file path** to `app.py`.
6. Click **Deploy**.

## Important note
Salary figures are broad illustrative monthly estimates, not verified job offers or guarantees. Abroad ranges are broad INR-equivalent estimates and vary greatly by country, profession, experience and exchange rate. Verify current salary and qualification information before making education or career decisions.

The built-in assistant is a transparent rule-based matching engine. It does not send student information to an external AI service and does not require an API key.
