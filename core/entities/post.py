"""Classes for storing post data.

Provides:
    BasePost: standard parent for post classes.
    Post: generic post class.
"""

from abc import ABC
from dataclasses import dataclass


@dataclass
class BasePost(ABC):
    """Base post class."""

    text: str
    author_id: int
    post_id: int | None = None


class Post(BasePost):
    """Stores post data."""
