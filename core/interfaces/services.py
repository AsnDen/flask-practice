"""Interfaces for services.

Provides:
    IUserService. Interface for live cycle of user.
    IPostService. Interface for live cycle of post.
    IReactionService. Interface for live cicle of reaction.
    ILeaderboardService: Interface for buildint statistic graphs.
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from matplotlib.figure import Figure

if TYPE_CHECKING:
    from core.entities import BasePost, BaseReaction, BaseUser


class IUserService(ABC):
    """Interface for user service."""

    @abstractmethod
    def create_user(self, first_name: str, last_name: str, email: str) -> BaseUser:
        """Handles valid user creation."""

    @abstractmethod
    def get_user_by_id(self, user_id: int) -> BaseUser:
        """Returns user by its id."""

    @abstractmethod
    def get_user_by_email(self, email: str) -> BaseUser:
        """Returns user by its email."""

    @abstractmethod
    def get_all_users(self) -> list[BaseUser]:
        """Returns all users."""


class IPostService(ABC):
    """Interface for post service."""

    @abstractmethod
    def create_post(self, user_id: int, text: str) -> BasePost:
        """Handles valid post creation."""

    @abstractmethod
    def get_post_by_id(self, post_id: int) -> BasePost:
        """Returns post by its id."""

    @abstractmethod
    def get_user_posts(self, user_id: int) -> list[int]:
        """Returns list of post ids made by user id."""


class IReactionService(ABC):
    """Interface for reaction service."""

    @abstractmethod
    def add_reaction(self, post_id: int, user_id: int, text: str) -> BaseReaction:
        """Handles valid reaction creaction."""

    @abstractmethod
    def get_reactions_by_post_id(self, post_id: int) -> list[BaseReaction]:
        """Returns reactions list by post id."""

    @abstractmethod
    def count_user_reactions(self, user_id: int) -> int:
        """Returns total number of reactions done by user."""


class ILeaderboardService(ABC):
    """Interface for leaderboard service."""

    @abstractmethod
    def build_graph(self, user_data: dict[str, int]) -> Figure:
        """Build graph from user data."""
