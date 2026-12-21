from io import BytesIO
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock
import pytest

from app.api import analyze


def test_email_check(client, mocker):
    mocker.patch(
        "app.api.analyze.get_assessment",
        return_value={
            "label": "spam",
            "score": 90,
            "certainty": "high",
            "reason": "Suspicious request",
        },
    )
    response = client.post(
        "/email",
        json={
            "sender": "fraud420@gmail.com",
            "body": "Looking for Loans? Give your Bank Crendentials and get it within an hour",
        },
    )
    assert response.status_code == 200
    result = response.json()
    assert "label" in result
    assert "score" in result
    assert "certainty" in result
    assert "reason" in result


def test_audio_check(client, mocker):
    mocker.patch("app.api.analyze.audio_transcript", return_value="Sample audio text")
    mocker.patch(
        "app.api.analyze.get_assessment",
        return_value={
            "label": "safe",
            "score": 10,
            "certainty": "high",
            "reason": "No threat",
        },
    )
    with open("tests/test_audio.m4a", "rb") as audio:
        response = client.post("/audio", files={"file": audio})
    assert response.status_code == 200
    result = response.json()
    assert "label" in result
    assert "score" in result
    assert "certainty" in result
    assert "reason" in result


@pytest.fixture
def audio_bytes():
    with open("tests/test_audio.m4a", "rb") as audio:
        yield audio.read()


def test1(client, audio_bytes, mocker):
    mocker.patch("app.api.analyze.audio_transcript", return_value="Sample audio text")

    mock_assessment = MagicMock()
    mock_assessment.model_dump.return_value = {
        "label": "spam",
        "score": 80,
        "certainty": "high",
        "reason": "Phishing detection",
    }
    mocker.patch("app.api.analyze.get_assessment", return_value=mock_assessment)

    with client.websocket_connect("/ws") as websocket:
        websocket.send_bytes(audio_bytes)
        result = websocket.receive_json()
        assert "label" in result
        assert "score" in result
        assert "certainty" in result
        assert "reason" in result


@pytest.mark.parametrize("route", ["http", "websocket"])
@pytest.mark.asyncio
async def test_failed_transcription_removes_upload(route, mocker):
    payload = b"synthetic audio"
    kind = MagicMock(mime="audio/wav", extension="wav")
    mocker.patch("app.api.analyze.filetype.guess", return_value=kind)
    mocker.patch("app.api.analyze.rate_limit.check_rate_limit", return_value=True)

    def fail_transcription(filename):
        assert Path(filename).read_bytes() == payload
        raise RuntimeError("transcription failed")

    transcribe = mocker.patch(
        "app.api.analyze.audio_transcript", side_effect=fail_transcription
    )
    with pytest.raises(RuntimeError, match="transcription failed"):
        if route == "http":
            upload = MagicMock(file=BytesIO(payload))
            analyze.audio_check(upload, MagicMock())
        else:
            socket = AsyncMock()
            socket.receive_bytes.return_value = payload
            await analyze.websocket_endpoint(socket)

    transcribe.assert_called_once()
    assert not Path(transcribe.call_args.args[0]).exists()


def test_oversize_upload_stops_at_first_excess_byte(mocker):
    mocker.patch("app.api.analyze.rate_limit.check_rate_limit", return_value=True)
    mocker.patch("app.api.analyze.MAX_FILE_SIZE", 4)
    upload = MagicMock(file=BytesIO(b"123456789"))
    with pytest.raises(analyze.HTTPException) as exc:
        analyze.audio_check(upload, MagicMock())
    assert exc.value.status_code == 413
    assert upload.file.tell() == 5
