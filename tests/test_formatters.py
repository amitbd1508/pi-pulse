"""Unit tests for the byte and duration formatters in app.py."""
from test_security import load

app = load()


def test_fmt_bytes_scales_units():
    assert app._fmt_bytes(0) == "0 B"
    assert app._fmt_bytes(512) == "512 B"
    assert app._fmt_bytes(1536) == "1.5 KB"
    assert app._fmt_bytes(5 * 1024 ** 2) == "5.0 MB"
    assert app._fmt_bytes(200 * 1024 ** 2) == "200 MB"


def test_fmt_bytes_caps_at_tb_and_handles_bad_input():
    assert app._fmt_bytes(2048 * 1024 ** 4).endswith("TB")
    assert app._fmt_bytes(None) == "0 B"
    assert app._fmt_bytes("abc") == "?"


def test_fmt_duration_units():
    assert app._fmt_duration(45) == "0m 45s"
    assert app._fmt_duration(3700) == "1h 1m"
    assert app._fmt_duration(90000) == "1d 1h"


def test_fmt_duration_clamps_and_handles_bad_input():
    assert app._fmt_duration(-5) == "0m 0s"
    assert app._fmt_duration(None) == "0m 0s"
    assert app._fmt_duration("x") == "?"
