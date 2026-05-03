import io
from http import HTTPStatus
from typing import TYPE_CHECKING, TypedDict, cast

from flask import Blueprint, Response, jsonify, request, send_file

if TYPE_CHECKING:
    from core import ILeaderboardService, IReactionService, IUserService


class GetListDict(TypedDict):
    type: str
    sort: str


class UserResponseDict(TypedDict):
    id: int
    first_name: str
    last_name: str
    email: str
    total_reactions: int


def create_leaderboard_blueprint(
    user_service: IUserService,
    reaction_service: IReactionService,
    leaderboard_service: ILeaderboardService,
) -> Blueprint:

    bp = Blueprint("leaderboard", __name__)

    @bp.get("/users/leaderboard")
    def get_user_list() -> tuple[Response, HTTPStatus]:  # pyright: ignore[reportUnusedFunction]
        data = cast("GetListDict", request.get_json())
        leaderboard = data.get("type")
        sort = data.get("sort")

        if leaderboard not in ("list", "graph"):
            return (jsonify({"message": "Wrong json data."}), HTTPStatus.BAD_REQUEST)

        if leaderboard == "list" and sort not in ("asc", "desc"):
            return (jsonify({"message": "Wrong json data."}), HTTPStatus.BAD_REQUEST)

        users = user_service.get_all_users()

        if leaderboard == "list":
            response_data: list[UserResponseDict] = []
            for user in users:
                user_id = cast("int", user.user_id)
                total_reactions = reaction_service.count_user_reactions(user_id)
                response_data.append(
                    {
                        "id": user_id,
                        "first_name": user.first_name,
                        "last_name": user.last_name,
                        "email": user.email,
                        "total_reactions": total_reactions,
                    }
                )

            response_data.sort(
                key=lambda x: (
                    x["total_reactions"] if sort == "asc" else -x["total_reactions"]
                )
            )

            return (
                jsonify(response_data),
                HTTPStatus.OK,
            )

        users_graph: dict[str, int] = {}
        for user in users:
            user_id = cast("int", user.user_id)
            total_reactions = reaction_service.count_user_reactions(user_id)
            users_graph[user.email] = total_reactions

        fig = leaderboard_service.build_graph(users_graph)

        img_buffer = io.BytesIO()

        fig.savefig(img_buffer, format="png", bbox_inches="tight")  # pyright: ignore[reportUnknownMemberType]

        _ = img_buffer.seek(0)

        return (
            send_file(img_buffer, mimetype="image/png"),
            HTTPStatus.OK,
        )

    return bp
