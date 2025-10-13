"""A test file for string utility functions."""
import pytest


def reverse_string(s):
    """Reverses a given string."""
    return s[::-1]


def test_reverse_string():
    """Test the reverse_string function."""
    assert reverse_string("hello") == "olleh"
    assert reverse_string("world") == "dlrow"
    assert reverse_string("") == ""
    assert reverse_string("a") == "a"
    assert reverse_string("12345") == "54321"
