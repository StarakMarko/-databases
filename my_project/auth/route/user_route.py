from flask import Blueprint

from my_project.auth.controller.user_controller import (
    create_user,
    delete_user,
    follow,
    get_followers,
    get_following,
    get_user,
    get_user_posts,
    list_users,
    unfollow,
    update_user,
)

bp = Blueprint("user_bp", __name__, url_prefix="/api/users")

bp.add_url_rule("/", view_func=list_users, methods=["GET"])
bp.add_url_rule("/", view_func=create_user, methods=["POST"])
bp.add_url_rule("/<int:user_id>", view_func=get_user, methods=["GET"])
bp.add_url_rule("/<int:user_id>", view_func=update_user, methods=["PUT"])
bp.add_url_rule("/<int:user_id>", view_func=delete_user, methods=["DELETE"])

bp.add_url_rule("/<int:user_id>/followers", view_func=get_followers, methods=["GET"])
bp.add_url_rule("/<int:user_id>/following", view_func=get_following, methods=["GET"])
bp.add_url_rule("/<int:user_id>/posts", view_func=get_user_posts, methods=["GET"])
bp.add_url_rule("/follow", view_func=follow, methods=["POST"])
bp.add_url_rule("/unfollow", view_func=unfollow, methods=["POST"])
