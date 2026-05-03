from http import HTTPStatus
from typing import TYPE_CHECKING, TypedDict, cast

from flask import Blueprint, Response, jsonify, request

from services import InvalidEmailError, UserAlreadyExistsError, UserNotFoundError

if TYPE_CHECKING:
    from core import IPostService, IReactionService, IUserService


class PostUserDict(TypedDict):
    first_name: str | None
    last_name: str | None
    email: str | None


class GetUserPostsDict(TypedDict):
    sort: str | None


class GetPostResponseDict(TypedDict):
    id: int
    author_id: int
    text: str
    reactions: list[str]


def create_user_blueprint(
    user_service: IUserService,
    post_service: IPostService,
    reaction_service: IReactionService,
) -> Blueprint:

    bp = Blueprint("users", __name__)

    @bp.post("/users/create")
    def create_user() -> tuple[Response, HTTPStatus]:  # pyright: ignore[reportUnusedFunction]
        data = cast("PostUserDict", request.get_json())
        first_name = data.get("first_name")
        last_name = data.get("last_name")
        email = data.get("email")

        if first_name is None or last_name is None or email is None:
            return (jsonify({"message": "Wrong json data."}), HTTPStatus.BAD_REQUEST)

        try:
            user = user_service.create_user(first_name, last_name, email)
        except InvalidEmailError:
            return (jsonify({"message": "Invalid email."}), HTTPStatus.BAD_REQUEST)
        except UserAlreadyExistsError:
            return (
                jsonify({"message": "User with this email already exists."}),
                HTTPStatus.BAD_REQUEST,
            )

        return (
            jsonify(
                {
                    "id": user.user_id,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "email": user.email,
                    "total_reactions": 0,
                    "posts": [],
                }
            ),
            HTTPStatus.OK,
        )

    @bp.get("/users/<int:user_id>")
    def get_user(user_id: int) -> tuple[Response, HTTPStatus]:  # pyright: ignore[reportUnusedFunction]

        try:
            user = user_service.get_user_by_id(user_id)
        except UserNotFoundError:
            return (
                jsonify({"message": "User not found."}),
                HTTPStatus.NOT_FOUND,
            )

        total_reactions = reaction_service.count_user_reactions(user_id)
        posts = post_service.get_user_posts(user_id)

        return (
            jsonify(
                {
                    "id": user.user_id,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "email": user.email,
                    "total_reactions": total_reactions,
                    "posts": posts,
                }
            ),
            HTTPStatus.OK,
        )

    @bp.get("/users/<int:user_id>/posts")
    def get_user_posts(user_id: int) -> tuple[Response, HTTPStatus]:  # pyright: ignore[reportUnusedFunction]
        data = cast("GetUserPostsDict", request.get_json())
        sort_type = data.get("sort")

        if sort_type not in ("asc", "desc"):
            return (jsonify({"message": "Wrong json data."}), HTTPStatus.BAD_REQUEST)

        try:
            _ = user_service.get_user_by_id(user_id)
        except UserNotFoundError:
            return (
                jsonify({"message": "User not found."}),
                HTTPStatus.NOT_FOUND,
            )

        posts = post_service.get_user_posts(user_id)
        posts_response: list[GetPostResponseDict] = []

        for post_id in posts:
            post = post_service.get_post_by_id(post_id)
            reactions = reaction_service.get_reactions_by_post_id(post_id)
            reactions = [reaction.text for reaction in reactions]
            posts_response.append(
                {
                    "id": post_id,
                    "author_id": post.author_id,
                    "text": post.text,
                    "reactions": reactions,
                }
            )

        posts_response.sort(
            key=lambda x: (
                len(x["reactions"]) if sort_type == "asc" else -len(x["reactions"])
            )
        )

        return (
            jsonify(posts_response),
            HTTPStatus.OK,
        )

    return bp
