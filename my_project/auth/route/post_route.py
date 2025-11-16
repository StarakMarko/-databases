from flask import Blueprint

from my_project.auth.controller.post_controller import (
    add_comment,
    add_media,
    create_post,
    delete_post,
    get_commenting_users,
    get_comments,
    get_media,
    get_post,
    get_posts_by_user,
    list_posts,
    update_post,
)

bp = Blueprint("post_bp", __name__, url_prefix="/api/posts")

bp.add_url_rule("/", view_func=list_posts, methods=["GET"])
bp.add_url_rule("/", view_func=create_post, methods=["POST"])
bp.add_url_rule("/<int:post_id>", view_func=get_post, methods=["GET"])
bp.add_url_rule("/<int:post_id>", view_func=update_post, methods=["PUT"])
bp.add_url_rule("/<int:post_id>", view_func=delete_post, methods=["DELETE"])

bp.add_url_rule("/user/<int:user_id>", view_func=get_posts_by_user, methods=["GET"])

bp.add_url_rule("/media", view_func=add_media, methods=["POST"])
bp.add_url_rule("/<int:post_id>/media", view_func=get_media, methods=["GET"])

bp.add_url_rule("/comment", view_func=add_comment, methods=["POST"])
bp.add_url_rule("/<int:post_id>/comments", view_func=get_comments, methods=["GET"])
bp.add_url_rule(
    "/<int:post_id>/commenting_users", view_func=get_commenting_users, methods=["GET"]
)
