"""The desktop dashboard exposes a Tailscale link driven by /api/addresses."""
import pathlib
import re

INDEX = (pathlib.Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")


def test_header_has_hidden_tailscale_link():
    assert re.search(r'<a[^>]*id="ts-link"[^>]*style="display:none"', INDEX)


def test_script_sets_link_from_tailscale_address_only():
    assert 'u.label === "Tailscale"' in INDEX
    assert '$("ts-link").href = ts.url' in INDEX
