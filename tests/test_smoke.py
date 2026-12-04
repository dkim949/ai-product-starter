from app.main import greet


def test_smoke() -> None:
    assert greet() == "hello"
