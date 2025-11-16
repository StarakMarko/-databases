from flask import request, jsonify
from my_project.auth.service.stories_service import StoriesService

svc = StoriesService()


def list_stories():
    s = svc.list()
    return jsonify([x.to_dict() for x in s]), 200


def get_story(story_id):
    s = svc.get(story_id)
    if not s:
        return {"message": "Not found"}, 404
    return jsonify(s.to_dict(with_relations=True)), 200


def create_story():
    data = request.json or {}
    s = svc.create(data)
    return jsonify(s.to_dict()), 201


def delete_story(story_id):
    ok = svc.delete(story_id)
    if not ok:
        return {"message": "Not found"}, 404
    return {"message": "Deleted"}, 200


def get_stories_by_user(user_id):
    s = svc.get_by_user(user_id)
    return jsonify([x.to_dict() for x in s]), 200
