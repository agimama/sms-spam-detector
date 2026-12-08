"""Clean messages the same way during training and in the app."""

from string import punctuation
from unicodedata import category


def clean_message(message: str) -> str:
    """Use lowercase letters, replace punctuation with spaces, and remove extra spaces."""
    spaced = "".join(
        " " if char in punctuation or category(char).startswith("P") else char
        for char in message.lower()
    )
    return " ".join(spaced.split())
