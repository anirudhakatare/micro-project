from app import app


def client():
    return app.test_client()


def test_home_page():
    r = client().get("/")
    assert r.status_code == 200
    assert b"Password Generator" in r.data


def test_generate_default():
    r = client().post("/api/generate", json={})
    body = r.get_json()
    assert r.status_code == 200
    assert len(body["password"]) == 16
    assert body["strength"] in {"Weak", "Fair", "Good", "Strong"}
    assert r.headers["Cache-Control"] == "no-store"


def test_generate_options():
    r = client().post("/api/generate", json={
        "length": 30, "upper": False, "lower": False, "symbols": False})
    pw = r.get_json()["password"]
    assert len(pw) == 30 and pw.isdigit()


def test_bad_length():
    r = client().post("/api/generate", json={"length": 500})
    assert r.status_code == 400 and "error" in r.get_json()


def test_non_numeric_length():
    assert client().post("/api/generate", json={"length": "abc"}).status_code == 400


def test_nothing_selected():
    r = client().post("/api/generate", json={
        "upper": False, "lower": False, "digits": False, "symbols": False})
    assert r.status_code == 400


def test_page_has_auth_and_vault_ui():
    html = client().get("/").data
    for marker in (b'id="view-login"', b'id="view-signup"', b'id="view-app"',
                   b'id="sv-account"', b'id="sv-user"', b'id="save"', b'id="list"'):
        assert marker in html


def test_page_has_new_generator_ui():
    html = client().get("/").data
    for marker in (b'id="passwordDisplay"', b'id="panel-passphrase"', b'id="panel-pin"',
                   b'id="generateBulkBtn"', b'id="historyList"', b'id="themeToggleBtn"',
                   b'data-preset="high"'):
        assert marker in html


def test_slider_range_comes_from_core():
    html = client().get("/").data
    assert b'id="lengthSlider" type="range" min="4" max="64"' in html
