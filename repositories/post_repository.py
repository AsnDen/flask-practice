"""Classes for post repositories.

Provides:
    PostRepository class for storing posts.
"""

from typing import TYPE_CHECKING, override

from core import IPostRepository

if TYPE_CHECKING:
    from core import BasePost


class PostRepository(IPostRepository):
    """A post repository to stores posts.

    Attributes:
        posts: The dictionary of posts by their ids.
    """

    # TODO (asnden): make it able to save and load.
    def __init__(
        self,
        posts: dict[int, BasePost] | None = None,
    ) -> None:
        """Initialize a post reository with posts dictionary."""
        self.posts: dict[int, BasePost] = {}
        self.user_index: dict[int, list[BasePost]] = {}
        self._current_id: int = 1

        if posts:
            self.posts = posts
            self._current_id = max(posts.keys()) + 1
            for post in self.posts.values():
                self.user_index[post.author_id] = [
                    *self.user_index.get(post.author_id, []),
                    post,
                ]

    @override
    def save(self, post: BasePost) -> BasePost:
        if post.post_id is None:
            post.post_id = self._current_id
            self._current_id += 1

        self.posts[post.post_id] = post
        self.user_index[post.author_id] = [
            *self.user_index.get(post.author_id, []),
            post,
        ]

        return post

    @override
    def get_by_id(self, post_id: int) -> BasePost | None:
        return self.posts.get(post_id)

    @override
    def get_by_user_id(self, user_id: int) -> list[BasePost] | None:
        return self.user_index.get(user_id)

    @override
    def delete_by_id(self, post_id: int) -> bool:
        post = self.posts.get(post_id)
        if post is None:
            return False

        del self.posts[post_id]
        self.user_index[post.author_id].remove(post)
        return True

    @override
    def delete_by_user_id(self, user_id: int) -> bool:
        posts = self.user_index.get(user_id)
        if posts is None:
            return False

        for post in posts:
            if post.post_id is None:
                return False
            res = self.delete_by_id(post.post_id)
            if not res:
                return False

        return True
