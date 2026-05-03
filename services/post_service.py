"""Provides PostService for handling postlive cycle."""

from typing import cast, override

from core import BasePost, IPostRepository, IPostService, Post
from services.exceptions import PostNotFoundError


class PostService(IPostService):
    """Post service for handling live cycle of posts.

    Attributes:
        repo: IPostRepository
    """

    def __init__(self, repo: IPostRepository) -> None:
        """Initialize post service with post repository."""
        self.repo: IPostRepository = repo

    @override
    def create_post(self, user_id: int, text: str) -> BasePost:
        post = Post(text, user_id)
        return self.repo.save(post)

    @override
    def get_post_by_id(self, post_id: int) -> BasePost:
        post = self.repo.get_by_id(post_id)

        if post is None:
            raise PostNotFoundError

        return post

    @override
    def get_user_posts(self, user_id: int) -> list[int]:
        posts = self.repo.get_by_user_id(user_id)

        if not posts:
            return []

        return [cast("int", post.post_id) for post in posts]
