"""Provides UserService for handling user live cycle."""

import re
from typing import override

from core import BaseUser, IUserRepository, IUserService, User
from services.exceptions import (
    InvalidEmailError,
    UserAlreadyExistsError,
    UserNotFoundError,
)


class UserService(IUserService):
    """User service for handling live cycle of users.

    Attributes:
        repo: IUserRepository
    """

    def __init__(self, repo: IUserRepository) -> None:
        """Initializes user service with user repository."""
        self.repo: IUserRepository = repo

    @override
    def create_user(self, first_name: str, last_name: str, email: str) -> BaseUser:
        if not self._is_email_valid(email):
            raise InvalidEmailError

        if self.repo.delete_by_email(email):
            raise UserAlreadyExistsError

        user = User(first_name, last_name, email)
        return self.repo.save(user)

    @override
    def get_user_by_email(self, email: str) -> BaseUser:
        user = self.repo.get_by_email(email)

        if user is None:
            raise UserNotFoundError

        return user

    @override
    def get_user_by_id(self, user_id: int) -> BaseUser:
        user = self.repo.get_by_id(user_id)

        if user is None:
            raise UserNotFoundError

        return user

    @staticmethod
    def _is_email_valid(email: str) -> bool:
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return re.match(pattern, email, re.IGNORECASE) is not None

    @override
    def get_all_users(self) -> list[BaseUser]:
        return self.repo.get_all_users()
