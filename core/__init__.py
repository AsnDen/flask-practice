"""Provides classes for entities and interfaces."""

from core.entities import BasePost, BaseReaction, BaseUser, Post, Reaction, User
from core.interfaces import (
    ILeaderboardService,
    IPostRepository,
    IPostService,
    IReactionRepository,
    IReactionService,
    IUserRepository,
    IUserService,
)

__all__ = [
    "BasePost",
    "BaseReaction",
    "BaseUser",
    "ILeaderboardService",
    "IPostRepository",
    "IPostService",
    "IReactionRepository",
    "IReactionService",
    "IUserRepository",
    "IUserService",
    "Post",
    "Reaction",
    "User",
]
