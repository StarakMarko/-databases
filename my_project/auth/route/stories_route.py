from flask import Blueprint
from my_project.auth.controller.stories_controller import (
    list_stories,
    get_story,
    create_story,
    delete_story,
    get_stories_by_user,
)

bp = Blueprint("stories_bp", __name__, url_prefix="/api/stories")

bp.add_url_rule("/", view_func=list_stories, methods=["GET"])
bp.add_url_rule("/", view_func=create_story, methods=["POST"])
bp.add_url_rule("/<int:story_id>", view_func=get_story, methods=["GET"])
bp.add_url_rule("/<int:story_id>", view_func=delete_story, methods=["DELETE"])
bp.add_url_rule("/user/<int:user_id>", view_func=get_stories_by_user, methods=["GET"])
