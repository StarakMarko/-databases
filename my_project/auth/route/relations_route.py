from flask import Blueprint, jsonify
from sqlalchemy.orm import joinedload

from extensions import db
from my_project.auth.domain.post import Post
from my_project.auth.domain.post_comment import PostComment
from my_project.auth.domain.user import User

bp = Blueprint("relations", __name__, url_prefix="/relations")


@bp.route("/users-with-posts", methods=["GET"])
def get_users_with_posts():
    """
    Gets all users and their posts (M:1).
    """
    users = db.session.query(User).options(joinedload(User.posts)).all()

    result = [
        {
            "user_id": user.id,
            "name": user.name,
            "posts": [{"id": post.id, "title": post.caption} for post in user.posts],
        }
        for user in users
    ]
    return jsonify(result)


@bp.route("/posts-with-comment-users", methods=["GET"])
def get_posts_with_comment_users():
    """
    Gets all posts and the users who commented on them (M:M).
    """
    posts = db.session.query(Post).options(joinedload(Post.comment_users)).all()

    result = [
        {
            "post_id": post.id,
            "title": post.caption,
            "comment_users": [
                {"id": user.id, "name": user.name} for user in post.comment_users
            ],
        }
        for post in posts
    ]
    return jsonify(result)
