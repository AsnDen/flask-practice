"""Provides general dataclasses for storing users and posts."""

from core.entities.post import BasePost, Post
from core.entities.reaction import BaseReaction, Reaction
from core.entities.user import BaseUser, User

__all__ = [
    "BasePost",
    "BaseReaction",
    "BaseUser",
    "Post",
    "Reaction",
    "User",
]
