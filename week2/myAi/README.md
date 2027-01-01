# MyAI

Small Flask chat app backed by the OpenAI API.

## Run locally

From this folder, install the dependencies and set `OPENAI_API_KEY` in `.env`:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. The chat endpoint is `POST /api/chat` and accepts
`{"message": "Hello"}`. Keep the API key in `.env`; `.gitignore` excludes it.
