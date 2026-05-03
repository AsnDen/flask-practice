"""Classes for reaction repositories.

Provides:
    ReactionRepository class for storing reactions.
"""

from typing import TYPE_CHECKING, override

from core import IReactionRepository

if TYPE_CHECKING:
    from core import BaseReaction


class ReactionRepository(IReactionRepository):
    """A reaction repository to stores reactions.

    Attributes:
        reactions: The dictionary of reactions by their ids.
        post_index: The dictionary of reactions by their posts.
    """

    def __init__(
        self,
        reactions: dict[int, BaseReaction] | None = None,
    ) -> None:
        """Initialize a reaction reository with reactions dictionary."""
        # TODO (asnden): make it able to save and load.
        self._current_id: int = 1
        self.reactions: dict[int, BaseReaction] = {}
        self.post_index: dict[int, list[BaseReaction]] = {}
        self.user_index: dict[int, list[BaseReaction]] = {}

        if reactions:
            self.reactions = reactions
            self._current_id = max(reactions.keys()) + 1
            for reaction in self.reactions.values():
                self.post_index[reaction.post_id] = [
                    *self.post_index.get(reaction.post_id, []),
                    reaction,
                ]
                self.user_index[reaction.user_id] = [
                    *self.user_index.get(reaction.user_id, []),
                    reaction,
                ]

    @override
    def save(self, reaction: BaseReaction) -> BaseReaction:
        if reaction.reaction_id is None:
            reaction.reaction_id = self._current_id
            self._current_id += 1

        self.reactions[reaction.reaction_id] = reaction
        self.post_index[reaction.post_id] = [
            *self.post_index.get(reaction.post_id, []),
            reaction,
        ]
        self.user_index[reaction.user_id] = [
            *self.user_index.get(reaction.user_id, []),
            reaction,
        ]

        return reaction

    @override
    def get_by_id(self, reaction_id: int) -> BaseReaction | None:
        return self.reactions.get(reaction_id)

    @override
    def get_by_post_id(self, post_id: int) -> list[BaseReaction] | None:
        return self.post_index.get(post_id)

    @override
    def get_by_user_id(self, user_id: int) -> list[BaseReaction] | None:
        return self.user_index.get(user_id)

    @override
    def delete_by_id(self, reaction_id: int) -> bool:
        reaction = self.reactions.get(reaction_id)
        if reaction is None:
            return False

        del self.reactions[reaction_id]
        self.post_index[reaction.post_id].remove(reaction)
        return True

    @override
    def delete_by_post_id(self, post_id: int) -> bool:
        reactions = self.post_index.get(post_id)
        if reactions is None:
            return False
        for reaction in reactions:
            if reaction.reaction_id is None:
                return False
            res = self.delete_by_id(reaction.reaction_id)
            if not res:
                return False

        return True

    @override
    def delete_by_user_id(self, user_id: int) -> bool:
        reactions = self.user_index.get(user_id)
        if reactions is None:
            return False
        for reaction in reactions:
            if reaction.reaction_id is None:
                return False
            res = self.delete_by_id(reaction.reaction_id)
            if not res:
                return False

        return True
