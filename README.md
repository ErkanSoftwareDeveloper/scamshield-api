# ScamShield API

A FastAPI-powered API for analyzing scam emails and scam  using local transcription and AI-based risk assessment.

## Features
Risk Assesment for:
-  Email scam analysis
-  Audio file scam analysis (e.g. recorded call)
-  Real-time audio analysis over WebSockets (e.g. live call)

## Project Structure

```text
app/
├── api/          # HTTP & WebSocket routes
├── models/       # Request and response models
├── services/     # AI, transcription, audio processing
├── config.py
└── main.py

tests/
```

## Getting Started
* Get your .env configured (look at example.env)
```bash
uv sync
uv run --env-file .env fastapi dev app/main.py
```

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
