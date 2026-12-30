import hashlib
import hmac
import importlib
import json

pytest = importlib.import_module("pytest")

TestClient = pytest.importorskip("fastapi.testclient").TestClient

main = importlib.import_module("app.main")
whatsapp = importlib.import_module("app.whatsapp")


SECRET = "test-app-secret"


def signed_payload(payload: dict) -> tuple[bytes, dict[str, str]]:
    body = json.dumps(payload).encode()
    signature = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    return body, {"X-Hub-Signature-256": f"sha256={signature}"}


def test_bad_signature_rejected(monkeypatch):
    monkeypatch.setenv("WHATSAPP_APP_SECRET", SECRET)
    client = TestClient(main.app)

    response = client.post(
        "/webhook",
        content=b'{"object":"whatsapp_business_account","entry":[]}',
        headers={"X-Hub-Signature-256": "sha256=invalid"},
    )

    assert response.status_code == 403


def test_verify_returns_challenge(monkeypatch):
    monkeypatch.setenv("WEBHOOK_VERIFY_TOKEN", "test-verify-token")
    client = TestClient(main.app)

    response = client.get(
        "/webhook",
        params={
            "hub.mode": "subscribe",
            "hub.verify_token": "test-verify-token",
            "hub.challenge": "challenge-value",
        },
    )

    assert response.status_code == 200
    assert response.text == "challenge-value"


def test_duplicate_id_handled_once(monkeypatch, tmp_path):
    monkeypatch.setenv("WHATSAPP_APP_SECRET", SECRET)
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "webhook.sqlite3"))
    calls = []
    sent = []

    async def fake_handler(message):
        calls.append(message)
        whatsapp.send_text(message.phone, "received")

    monkeypatch.setattr(main, "handle_inbound", fake_handler)
    monkeypatch.setattr(whatsapp, "send_text", lambda phone, body: sent.append((phone, body)))
    client = TestClient(main.app)
    payload = {
        "object": "whatsapp_business_account",
        "entry": [
            {
                "changes": [
                    {
                        "value": {
                            "messages": [
                                {
                                    "id": "wamid.duplicate-test",
                                    "from": "254700000000",
                                    "type": "text",
                                    "text": {"body": "Hello"},
                                }
                            ]
                        }
                    }
                ]
            }
        ],
    }
    body, headers = signed_payload(payload)

    first = client.post("/webhook", content=body, headers=headers)
    second = client.post("/webhook", content=body, headers=headers)

    assert first.status_code == second.status_code == 200
    assert len(calls) == 1
    assert sent == [("254700000000", "received")]
