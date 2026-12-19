import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import get_message


def test_get_message():
    assert get_message() == "Hello from Python Docker app!"
