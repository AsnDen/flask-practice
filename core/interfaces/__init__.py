"""Provides interface classes for repositories."""

from core.interfaces.repositories import (
    IPostRepository,
    IReactionRepository,
    IUserRepository,
)
from core.interfaces.services import (
    ILeaderboardService,
    IPostService,
    IReactionService,
    IUserService,
)

__all__ = [
    "ILeaderboardService",
    "IPostRepository",
    "IPostService",
    "IReactionRepository",
    "IReactionService",
    "IUserRepository",
    "IUserService",
]
