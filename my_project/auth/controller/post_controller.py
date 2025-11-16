from flask import request, jsonify
from my_project.auth.service.post_service import PostService

svc = PostService()


def list_posts():
    posts = svc.list()
    return jsonify([p.to_dict() for p in posts]), 200


def get_post(post_id):
    p = svc.get(post_id)
    if not p:
        return {"message": "Not found"}, 404
    return jsonify(p.to_dict(with_relations=True)), 200


def create_post():
    data = request.json or {}
    p = svc.create(data)
    return jsonify(p.to_dict()), 201


def update_post(post_id):
    data = request.json or {}
    p = svc.update(post_id, data)
    if not p:
        return {"message": "Not found"}, 404
    return jsonify(p.to_dict()), 200


def delete_post(post_id):
    ok = svc.delete(post_id)
    if not ok:
        return {"message": "Not found"}, 404
    return {"message": "Deleted"}, 200


def get_posts_by_user(user_id):
    ps = svc.get_by_user(user_id)
    return jsonify([p.to_dict() for p in ps]), 200


def add_media():
    data = request.json or {}
    m = svc.add_media(data)
    return jsonify(m.to_dict()), 201


def get_media(post_id):
    ms = svc.get_media(post_id)
    return jsonify([m.to_dict() for m in ms]), 200


def add_comment():
    data = request.json or {}
    c = svc.add_comment(data)
    return jsonify(c.to_dict()), 201


def get_comments(post_id):
    cs = svc.get_comments(post_id)
    return jsonify([c.to_dict() for c in cs]), 200


def get_commenting_users(post_id):
    users = svc.get_commenting_users(post_id)
    return jsonify([u.to_dict() for u in users]), 200
