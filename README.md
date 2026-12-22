# Vani's replica

A small, private-preview personal AI representative web app. This first version uses a confirmed-facts knowledge base and simple retrieval rules, so it does not invent details or require an AI API key.

## Features
- Chat about Vani's confirmed identity, education, skills, interests and projects.
- Unknown questions receive an explicit "not confirmed" response.
- Draft messages for Vani to review; nothing is sent automatically.
- Optional access-code gate using `APP_PASSWORD`.
- Render deployment blueprint included.

## Run locally (Windows)
1. Install Python 3.11 or 3.12.
2. Open this folder in VS Code.
3. In the VS Code terminal:
   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Set a private access code (optional locally):
   ```powershell
   $env:APP_PASSWORD="your-private-code"
   $env:SESSION_SECRET="use-a-long-random-value"
   python app.py
   ```
5. Open http://127.0.0.1:5000

## Deploy on Render
1. Create a GitHub repository and upload this project.
2. In Render, choose **New + → Blueprint** and connect the repository.
3. Render reads `render.yaml`. Set `APP_PASSWORD` to an access code only you share with your brother.
4. Deploy and wait for the health check to pass.
5. Share the generated `https://...onrender.com` URL and the access code privately.

## Important
- This is a rule-based MVP, not an LLM-powered open-ended AI chatbot yet.
- Do not put API keys, passwords, private contact details, or other sensitive information in the knowledge base.
- `APP_PASSWORD` protects the site with one shared access code; anyone with the code can view it.
- Message drafts are not sent by this app.
- Update `knowledge_base.py` only with facts Vani has approved.
