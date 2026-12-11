"""Security regression tests. Run with: python3 -m pytest tests -q"""
import importlib.util
import os
import pathlib

import pytest

APP = pathlib.Path(__file__).resolve().parent.parent / "app.py"


def load(**env):
    keys = ("PI_MONITOR_HOST", "PI_MONITOR_CHAT_TOKEN")
    saved = {k: os.environ.pop(k, None) for k in keys}
    os.environ.update(env)
    try:
        spec = importlib.util.spec_from_file_location("pulse_app", APP)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod
    finally:
        for k in keys:
            os.environ.pop(k, None)
            if saved[k] is not None:
                os.environ[k] = saved[k]


@pytest.mark.parametrize("raw,secret", [
    ("app --password=hunter2 --port 80", "hunter2"),
    ("curl -H 'Authorization: Bearer abc123xyz' http://x", "abc123xyz"),
    ("mysql://root:s3cret@db/x", "s3cret"),
    ("run TELEGRAM_BOT_TOKEN=1234567890:AAFexampleexampleexampleexample12345", "AAFexample"),
    ("tool --api-key sk-abcdefghijklmnopqrstuvwx", "sk-abcdefghijklmnopqrstuvwx"),
    ("x ghp_abcdefghijklmnopqrstuvwxyz0123", "ghp_abcdefghijklmnopqrstuvwxyz0123"),
])
def test_redact_hides_secrets(raw, secret):
    assert secret not in load().redact(raw)


def test_redact_keeps_normal_commands():
    assert load().redact("python3 -m http.server 8000") == "python3 -m http.server 8000"


def test_default_bind_is_loopback():
    assert load().HOST == "127.0.0.1"


def test_chat_disabled_on_open_network_without_key():
    mod = load(PI_MONITOR_HOST="0.0.0.0")
    client = mod.app.test_client()
    assert client.get("/api/chat").status_code == 401
    assert client.post("/api/chat", json={"message": "hi"}).status_code == 401


def test_chat_key_checked_and_rate_limited():
    mod = load(PI_MONITOR_HOST="0.0.0.0", PI_MONITOR_CHAT_TOKEN="right-key")
    client = mod.app.test_client()
    assert client.get("/api/chat", headers={"X-Chat-Token": "right-key"}).status_code == 200
    assert client.get("/api/chat", headers={"X-Chat-Token": "wrong"}).status_code == 401
    for _ in range(12):
        client.get("/api/chat", headers={"X-Chat-Token": "wrong"})
    assert client.get("/api/chat", headers={"X-Chat-Token": "right-key"}).status_code == 401


def test_security_headers_and_no_traversal():
    client = load().app.test_client()
    resp = client.get("/")
    assert resp.headers["X-Frame-Options"] == "DENY"
    assert resp.headers["X-Content-Type-Options"] == "nosniff"
    assert "frame-ancestors 'none'" in resp.headers["Content-Security-Policy"]
    assert "frame-src 'self' http://*:9131" in resp.headers["Content-Security-Policy"]  # Tasks tab iframe
    assert client.get("/static/../app.py").status_code == 404
