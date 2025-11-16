from flask import jsonify, request

from my_project.auth.domain.user import User
from my_project.auth.service.user_service import UserService

svc = UserService()


def list_users():
    users = svc.list()
    return jsonify([u.to_dict() for u in users]), 200


def get_user(user_id):
    u = svc.get(user_id)
    if not u:
        return {"message": "Not found"}, 404
    return jsonify(u.to_dict()), 200


def create_user():
    data = request.json or {}
    u = svc.create(data)
    return jsonify(u.to_dict()), 201


def update_user(user_id):
    data = request.json or {}
    u = svc.update(user_id, data)
    if not u:
        return {"message": "Not found"}, 404
    return jsonify(u.to_dict()), 200


def delete_user(user_id):
    ok = svc.delete(user_id)
    if not ok:
        return {"message": "Not found"}, 404
    return {"message": "Deleted"}, 200


def get_followers(user_id):
    f = svc.followers(user_id)
    return jsonify([x.to_dict() for x in f]), 200


def get_following(user_id):
    f = svc.following(user_id)
    return jsonify([x.to_dict() for x in f]), 200


def follow(user_id):
    body = request.json or {}
    follower_id = body.get("follower_id")
    following_id = body.get("following_id")
    if not follower_id or not following_id:
        return {"message": "Provide follower_id and following_id"}, 400
    f = svc.follow(follower_id, following_id)
    return jsonify(f.to_dict()), 201


def unfollow(user_id):
    body = request.json or {}
    follower_id = body.get("follower_id")
    following_id = body.get("following_id")
    if not follower_id or not following_id:
        return {"message": "Provide follower_id and following_id"}, 400
    ok = svc.unfollow(follower_id, following_id)
    return ({"message": "Deleted"}, 200) if ok else ({"message": "Not found"}, 404)


def get_user_posts(user_id):
    user = User.query.get(user_id)
    if not user:
        return {"message": "User not found"}, 404

    posts = user.posts

    result = [post.to_dict() for post in posts]
    return jsonify(result), 200
