# ScamShield API

ScamShield is a FastAPI service that analyzes email text and audio for scam indicators using local transcription and the DeepSeek API.

## Features
Risk assessment for:
- Email text
- Uploaded audio files
- Live audio over WebSockets

## Project Structure

```text
app/
├── api/          # HTTP and WebSocket routes
├── models/       # Request and response models
├── services/     # AI, transcription, audio processing
├── config.py
└── main.py

tests/
```

## Getting Started

Python 3.13 and `uv` are required. Create a local environment file:

```bash
cp example.env .env
uv sync
uv run --env-file .env fastapi dev app/main.py
```

Set `DEEPSEEK_API_KEY` in `.env`. `MAX_FILE_SIZE` is optional and defaults to
25 MB. The application starts a Swagger UI and OpenAPI documentation through FastAPI.

## Tests

Install development dependencies and run the test suite:

```bash
uv sync --only-group dev --no-install-project
DEEPSEEK_API_KEY=test-only-key uv run --no-sync pytest
```

The test suite uses mocked assessments, Redis, and Whisper transcription; it does not require
a real API call or the Whisper/Torch model stack.

## Contributing

Contributions are welcome.

- Keep the code simple and readable.
- NOAI contributions are preferred.


- For First Time Contribution 
    - Look for issues labeled **`first-time-contribution`**. I'll keep them small and beginner-friendly so anyone can make their first contribution.
- Have fun!
