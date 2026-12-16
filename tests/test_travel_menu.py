"""Travel OS is served by Pi Pulse at /travel/ and linked from the header Apps menu."""
import importlib.util
import pathlib

import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
APP = ROOT / "app.py"


@pytest.fixture()
def load_app(monkeypatch):
    """Return a loader; the env var stays set for the whole test (the app reads it per request)."""

    def _load(travel_dir):
        monkeypatch.setenv("TRAVEL_OS_DIST", str(travel_dir))
        spec = importlib.util.spec_from_file_location("pulse_app_travel", APP)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.app.test_client()

    return _load


@pytest.fixture()
def dist(tmp_path):
    (tmp_path / "index.html").write_text("<base href=\"/travel/\"><div>travel</div>", encoding="utf-8")
    (tmp_path / "main.js").write_text("console.log(1)", encoding="utf-8")
    return tmp_path


def test_serves_index_and_assets(load_app, dist):
    c = load_app(dist)
    assert c.get("/travel/").status_code == 200
    assert b"travel" in c.get("/travel/").data
    assert c.get("/travel/main.js").status_code == 200


def test_unknown_route_falls_back_to_index(load_app, dist):
    c = load_app(dist)
    r = c.get("/travel/trips/42")
    assert r.status_code == 200
    assert b"<base href" in r.data


def test_travel_without_slash_redirects(load_app, dist):
    c = load_app(dist)
    r = c.get("/travel")
    assert r.status_code == 301
    assert r.headers["Location"].endswith("/travel/")


def test_missing_build_returns_503(load_app, tmp_path):
    c = load_app(tmp_path / "nope")
    assert c.get("/travel/").status_code == 503


def test_path_traversal_is_blocked(load_app, dist):
    c = load_app(dist)
    r = c.get("/travel/..%2fapp.py")
    assert r.status_code in (200, 404)
    assert b"pulse" not in r.data and b"@app" not in r.data


def test_header_has_apps_menu_with_travel_link():
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert 'class="app-menu"' in html
    assert 'id="travel-link"' in html
    assert '$("travel-link").href' in html
