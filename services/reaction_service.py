"""Provides ReactionService for handling reactionlive cycle."""

from typing import override

from core import BaseReaction, IReactionRepository, IReactionService, Reaction


class ReactionService(IReactionService):
    """Reaction service for handling live cycle of reactions.

    Attributes:
        repo: IReactionRepository
    """

    def __init__(self, repo: IReactionRepository) -> None:
        """Initialize reaction service with reaction repository."""
        self.repo: IReactionRepository = repo

    @override
    def add_reaction(self, post_id: int, user_id: int, text: str) -> BaseReaction:
        reaction = Reaction(text, user_id, post_id)
        return self.repo.save(reaction)

    @override
    def get_reactions_by_post_id(self, post_id: int) -> list[BaseReaction]:
        reactions = self.repo.get_by_post_id(post_id)

        if not reactions:
            return []

        return reactions

    @override
    def count_user_reactions(self, user_id: int) -> int:
        reactions = self.repo.get_by_user_id(user_id)

        if not reactions:
            return 0

        return len(reactions)
