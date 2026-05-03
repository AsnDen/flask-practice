"""Classes for user repositories.

Provides:
    UserRepository class for storing users.
"""

from typing import TYPE_CHECKING, override

from core import IUserRepository

if TYPE_CHECKING:
    from core import BaseUser


class UserRepository(IUserRepository):
    """A user repository to stores users.

    Attributes:
        users: The dictionary of users by their ids.
        email_index: The dictionary of users by their emails.
    """

    def __init__(
        self,
        users: dict[int, BaseUser] | None = None,
    ) -> None:
        """Initialize a user reository with users dictionary."""
        # TODO (asnden): make it able to save and load.
        self._current_id: int = 1
        self.users: dict[int, BaseUser] = {}
        self.email_index: dict[str, BaseUser] = {}

        if users:
            self.users = users
            self._current_id = max(users.keys()) + 1
            for user in self.users.values():
                self.email_index[user.email] = user

    @override
    def save(self, user: BaseUser) -> BaseUser:
        if user.user_id is None:
            user.user_id = self._current_id
            self._current_id += 1

        self.users[user.user_id] = user
        self.email_index[user.email] = user

        return user

    @override
    def get_by_id(self, user_id: int) -> BaseUser | None:
        return self.users.get(user_id)

    @override
    def get_by_email(self, email: str) -> BaseUser | None:
        return self.email_index.get(email)

    @override
    def delete_by_id(self, user_id: int) -> bool:
        user = self.users.get(user_id)
        if user is None:
            return False

        del self.users[user_id]
        del self.email_index[user.email]
        return True

    @override
    def delete_by_email(self, email: str) -> bool:
        user = self.email_index.get(email)
        if user is None or user.user_id is None:
            return False
        return self.delete_by_id(user.user_id)

    @override
    def get_all_users(self) -> list[BaseUser]:
        return list(self.users.values())
