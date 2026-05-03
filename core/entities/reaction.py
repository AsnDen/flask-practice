"""Classes for storing reaction data.

Provides:
    BaseReaction: standard parent for reaction classes.
    Reaction: generic reaction class.
"""

from abc import ABC
from dataclasses import dataclass


@dataclass
class BaseReaction(ABC):
    """Base reaction class."""

    text: str
    post_id: int
    user_id: int
    reaction_id: int | None = None


class Reaction(BaseReaction):
    """Stores reaction data."""
