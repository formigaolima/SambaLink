# SambaLink API

## Run locally

1. Create a virtual environment and activate it.
2. Install dependencies: `pip install -r requirements.txt`.
3. Set `OPENAI_API_KEY` in your local environment (never commit it).
4. Start the server from this folder: `uvicorn main:app --reload`.
5. Open `/docs` for the interactive API documentation and `/health` for the health check.

The AI endpoint is `POST /ai/chat` with JSON such as:

```json
{"message":"Sugira ideias para um evento cultural brasileiro na Itália.","language":"pt"}
```

The endpoint is a starter, not production-ready. Add authentication, rate limiting, monitoring, privacy controls, and robust tests before public deployment.
