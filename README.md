# ScamShield API

This is a fork of [ashrafee-dev/scamshield-api](https://github.com/ashrafee-dev/scamshield-api). My [CORS configuration change](https://github.com/ashrafee-dev/scamshield-api/pull/83) was merged upstream.

The API assesses email text and audio for signs of a scam. Audio is transcribed locally. The service sends the text to DeepSeek for assessment. Use synthetic examples when testing.

| Route | Input |
| --- | --- |
| `POST /email` | Email text in the JSON `body` field |
| `POST /audio` | An audio upload in the `file` field |
| `WebSocket /ws` | One audio file per binary message |

## Local setup

Use Python 3.13 or later with `uv`. Start Redis on `localhost:6379` for rate limiting. Create a local `.env` using [example.env](example.env) as a template and set `DEEPSEEK_API_KEY`. Keep the key out of version control.

```bash
uv sync
uv run --env-file .env fastapi dev app/main.py
```

See the [routes](app/api/analyze.py) for accepted audio formats. Set `MAX_FILE_SIZE` in bytes to change the [upload limit](app/config.py). It defaults to 25 MiB per file or WebSocket message.

## Tests

```bash
uv sync --only-group dev --no-install-project
DEEPSEEK_API_KEY=test-only-key uv run --no-sync pytest
```

The tests replace the assessment service, Redis and Whisper with test doubles. They run without live API calls or model downloads.

## Contributing

Contributions are welcome.

- Keep the code simple and readable.
- NOAI contributions are preferred.
- For a first contribution, look for issues labeled `first-time-contribution`.
