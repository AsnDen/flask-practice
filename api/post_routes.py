from http import HTTPStatus
from typing import TYPE_CHECKING, TypedDict, cast

from flask import Blueprint, Response, jsonify, request

from services import PostNotFoundError, UserNotFoundError

if TYPE_CHECKING:
    from core import IPostService, IReactionService, IUserService


class PostPostDict(TypedDict):
    author_id: int | None
    text: str | None


class PostReactionDict(TypedDict):
    user_id: int | None
    reaction: str | None


def create_post_blueprint(
    user_service: IUserService,
    post_service: IPostService,
    reaction_service: IReactionService,
) -> Blueprint:

    bp = Blueprint("posts", __name__)

    @bp.post("/posts/create")
    def create_post() -> tuple[Response, HTTPStatus]:  # pyright: ignore[reportUnusedFunction]
        data = cast("PostPostDict", request.get_json())
        author_id = data.get("author_id")
        text = data.get("text")

        if author_id is None or text is None:
            return (jsonify({"message": "Wrong json data."}), HTTPStatus.BAD_REQUEST)

        try:
            _ = user_service.get_user_by_id(author_id)
        except UserNotFoundError:
            return (
                jsonify({"message": "User not found."}),
                HTTPStatus.BAD_REQUEST,
            )

        post = post_service.create_post(author_id, text)

        return (
            jsonify(
                {
                    "id": post.post_id,
                    "author_id": post.author_id,
                    "text": post.text,
                    "reactions": [],
                }
            ),
            HTTPStatus.OK,
        )

    @bp.get("/posts/<int:post_id>")
    def get_post(post_id: int) -> tuple[Response, HTTPStatus]:  # pyright: ignore[reportUnusedFunction]

        try:
            post = post_service.get_post_by_id(post_id)
        except PostNotFoundError:
            return (
                jsonify({"message": "Post not found."}),
                HTTPStatus.NOT_FOUND,
            )

        reactions = reaction_service.get_reactions_by_post_id(post_id)
        reactions = [reaction.text for reaction in reactions]

        return (
            jsonify(
                {
                    "id": post.post_id,
                    "author_id": post.author_id,
                    "text": post.text,
                    "reactions": reactions,
                }
            ),
            HTTPStatus.OK,
        )

    @bp.post("/posts/<int:post_id>/reaction")
    def create_reaction(post_id: int) -> tuple[Response, HTTPStatus]:  # pyright: ignore[reportUnusedFunction]
        data = cast("PostReactionDict", request.get_json())
        user_id = data.get("user_id")
        reaction = data.get("reaction")

        if user_id is None or reaction is None:
            return (jsonify({"message": "Wrong json data."}), HTTPStatus.BAD_REQUEST)

        try:
            _ = post_service.get_post_by_id(post_id)
        except PostNotFoundError:
            return (Response(), HTTPStatus.NOT_FOUND)

        try:
            _ = user_service.get_user_by_id(user_id)
        except UserNotFoundError:
            return (Response(), HTTPStatus.NOT_FOUND)

        _ = reaction_service.add_reaction(user_id, post_id, reaction)

        return (Response(), HTTPStatus.OK)

    return bp
