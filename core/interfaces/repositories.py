"""Provides interfaces for repositories.

Provides:
    IUserRepository for storing users
    IPostRepository for storing posts
"""

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from core.entities import BasePost, BaseReaction, BaseUser


class IUserRepository(ABC):
    """Interface for user repository."""

    @abstractmethod
    def save(self, user: BaseUser) -> BaseUser:
        """Saves user in repository."""

    @abstractmethod
    def get_by_id(self, user_id: int) -> BaseUser | None:
        """Gets user by its id."""

    @abstractmethod
    def get_by_email(self, email: str) -> BaseUser | None:
        """Gets user by its email."""

    @abstractmethod
    def delete_by_id(self, user_id: int) -> bool:
        """Deletes user by its id."""

    @abstractmethod
    def delete_by_email(self, email: str) -> bool:
        """Deletes user by its email."""

    @abstractmethod
    def get_all_users(self) -> list[BaseUser]:
        """Returns all users."""


class IPostRepository(ABC):
    """Interface for post repository."""

    @abstractmethod
    def save(self, post: BasePost) -> BasePost:
        """Saves post in repository."""

    @abstractmethod
    def get_by_id(self, post_id: int) -> BasePost | None:
        """Gets post by its id."""

    @abstractmethod
    def get_by_user_id(self, user_id: int) -> list[BasePost] | None:
        """Gets posts by user id."""

    @abstractmethod
    def delete_by_id(self, post_id: int) -> bool:
        """Deletes post by its id."""

    @abstractmethod
    def delete_by_user_id(self, user_id: int) -> bool:
        """Deletes post by user id."""


class IReactionRepository(ABC):
    """Interface for reaction repository."""

    @abstractmethod
    def save(self, reaction: BaseReaction) -> BaseReaction:
        """Saves reaction in repository."""

    @abstractmethod
    def get_by_id(self, reaction_id: int) -> BaseReaction | None:
        """Gets reaction by its id."""

    @abstractmethod
    def get_by_post_id(self, post_id: int) -> list[BaseReaction] | None:
        """Gets reactions by post id."""

    @abstractmethod
    def get_by_user_id(self, user_id: int) -> list[BaseReaction] | None:
        """Gets reactions by user id."""

    @abstractmethod
    def delete_by_id(self, reaction_id: int) -> bool:
        """Deletes reaction by its id."""

    @abstractmethod
    def delete_by_post_id(self, post_id: int) -> bool:
        """Deletes reactions by post id."""

    @abstractmethod
    def delete_by_user_id(self, user_id: int) -> bool:
        """Deletes reactions by user id."""
