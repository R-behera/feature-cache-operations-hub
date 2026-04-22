from src.app.main import app


def test_title():
    assert app.title == 'Feature Cache Operations Hub'
