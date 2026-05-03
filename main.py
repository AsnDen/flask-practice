from flask import Flask

from api import (
    create_leaderboard_blueprint,
    create_post_blueprint,
    create_user_blueprint,
)
from repositories import PostRepository, ReactionRepository, UserRepository
from services import LeaderboardService, PostService, ReactionService, UserService


def main() -> None:
    """Entry point."""
    app = Flask(__name__)

    user_repository = UserRepository()
    post_repository = PostRepository()
    reaction_repository = ReactionRepository()

    user_service = UserService(user_repository)
    post_service = PostService(post_repository)
    reaction_service = ReactionService(reaction_repository)
    leaderboard_service = LeaderboardService()

    user_blueprint = create_user_blueprint(user_service, post_service, reaction_service)
    post_blueprint = create_post_blueprint(user_service, post_service, reaction_service)
    leaderboard_blueprint = create_leaderboard_blueprint(
        user_service, reaction_service, leaderboard_service
    )

    app.register_blueprint(user_blueprint)
    app.register_blueprint(post_blueprint)
    app.register_blueprint(leaderboard_blueprint)

    app.run()


if __name__ == "__main__":
    main()
