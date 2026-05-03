"""Classes for storing user data.

Provides:
    BaseUser: standard parent for user classes.
    User: generic user class.
"""

from abc import ABC
from dataclasses import dataclass


@dataclass
class BaseUser(ABC):
    """Stores base user data."""

    first_name: str
    last_name: str
    email: str
    user_id: int | None = None


class User(BaseUser):
    """Stores user data."""
