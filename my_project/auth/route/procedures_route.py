from flask import Blueprint

from my_project.auth.controller.procedures_controller import (
    add_user_sp,
    get_post_stats,
    insert_noname_package,
    link_post_tag,
    split_table_random,
)

bp = Blueprint("procedures_bp", __name__, url_prefix="/api/procedures")

bp.add_url_rule("/add-user", view_func=add_user_sp, methods=["POST"])
bp.add_url_rule("/link-post-tag", view_func=link_post_tag, methods=["POST"])
bp.add_url_rule("/insert-noname-package", view_func=insert_noname_package, methods=["POST"])
bp.add_url_rule("/post-stats", view_func=get_post_stats, methods=["GET"])
bp.add_url_rule("/split-table", view_func=split_table_random, methods=["POST"])
