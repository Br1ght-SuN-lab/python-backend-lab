import pytest

from server import app, get_port


@pytest.fixture
def client():
    return app.test_client()


def test_server_info(client) -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.get_data(as_text=True) == "My server"


def test_author(client) -> None:
    response = client.get("/author")
    assert response.status_code == 200
    assert response.json == {"name": "Egor", "course": 2, "age": 20}


@pytest.mark.parametrize(
    "query, expected",
    [("a=1&b=2", 3), ("a=-5&b=4", -1), ("a=abc&b=2", None), ("a=1", None)],
)
def test_sum(client, query: str, expected: int | None) -> None:
    response = client.get(f"/sum?{query}")
    assert response.status_code == 200
    assert response.json == {"sum": expected}


def test_port_from_config(monkeypatch: pytest.MonkeyPatch, tmp_path) -> None:
    (tmp_path / ".env").write_text("PORT=5050\n", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    assert get_port() == 5050


def test_default_port(monkeypatch: pytest.MonkeyPatch, tmp_path) -> None:
    monkeypatch.chdir(tmp_path)
    assert get_port() == 5000
