"""Tests for hello module."""
from hello.hello import hello


def test_hello_default():
    """Test default greeting."""
    assert hello() == "Hello world!"


def test_hello_upper():
    """Test uppercase greeting."""
    assert hello("upper") == "HELLO WORLD!"


def test_hello_lower():
    """Test lowercase greeting."""
    assert hello("lower") == "hello world!"


def test_hello_title():
    """Test title case greeting."""
    assert hello("title") == "Hello World!"


def test_hello_unknown_mode():
    """Test unknown mode returns default greeting."""
    assert hello("something") == "Hello world!"
