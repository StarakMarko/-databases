from flask import jsonify, request
from sqlalchemy import text

from extensions import db


def add_user_sp():
    """Call sp_add_user stored procedure to add a new user."""
    data = request.json or {}

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    display_name = data.get("display_name")

    if not all([name, email, password, display_name]):
        return {
            "message": "All fields required: name, email, password, display_name"
        }, 400

    try:
        sql = text("CALL sp_add_user(:name, :email, :password, :display_name)")
        db.session.execute(
            sql,
            {
                "name": name,
                "email": email,
                "password": password,
                "display_name": display_name,
            },
        )
        db.session.commit()

        return (
            jsonify(
                {
                    "message": "User created successfully via stored procedure",
                    "data": {
                        "name": name,
                        "email": email,
                        "display_name": display_name,
                    },
                }
            ),
            201,
        )
    except Exception as e:
        db.session.rollback()
        return {"message": f"Error: {str(e)}"}, 500


def link_post_tag():
    """Call sp_link_post_tag_by_names to link a post with a tag."""
    data = request.json or {}

    post_caption = data.get("post_caption")
    tag_name = data.get("tag_name")

    if not all([post_caption, tag_name]):
        return {"message": "Both post_caption and tag_name are required"}, 400

    try:
        sql = text("CALL sp_link_post_tag_by_names(:caption, :tag)")
        db.session.execute(sql, {"caption": post_caption, "tag": tag_name})
        db.session.commit()

        return (
            jsonify(
                {
                    "message": "Post and tag linked successfully",
                    "data": {"post_caption": post_caption, "tag_name": tag_name},
                }
            ),
            200,
        )
    except Exception as e:
        db.session.rollback()
        return {"message": f"Error: {str(e)}"}, 500


def insert_noname_package():
    """Call sp_insert_noname_package to insert 10 'Noname' users."""
    try:
        sql = text("CALL sp_insert_noname_package()")
        db.session.execute(sql)
        db.session.commit()

        return (
            jsonify(
                {
                    "message": "Noname package inserted successfully",
                    "info": "10 users with names 'Noname1' to 'Noname10' created",
                }
            ),
            200,
        )
    except Exception as e:
        db.session.rollback()
        return {"message": f"Error: {str(e)}"}, 500


def get_post_stats():
    """Call sp_show_post_stats to get post statistics."""
    try:
        sql = text("CALL sp_show_post_stats()")
        result = db.session.execute(sql)

        rows = result.fetchall()

        if rows and len(rows) > 0:
            row = rows[0]
            return (
                jsonify(
                    {
                        "total_posts": int(row[0]),
                        "average_caption_length": float(row[1]),
                    }
                ),
                200,
            )
        else:
            return jsonify({"total_posts": 0, "average_caption_length": 0.0}), 200
    except Exception as e:
        return {"message": f"Error: {str(e)}"}, 500


def split_table_random():
    """Call sp_split_parent_random to split a table randomly into two parts."""
    data = request.json or {}

    table_name = data.get("table_name")

    if not table_name:
        return {"message": "table_name is required"}, 400

    try:
        sql = text("CALL sp_split_parent_random(:tbl)")
        db.session.execute(sql, {"tbl": table_name})
        db.session.commit()

        return (
            jsonify(
                {
                    "message": f"Table '{table_name}' split successfully into two random partitions",
                    "info": "Check your database for new tables with '_partA_' and '_partB_' suffixes",
                }
            ),
            200,
        )
    except Exception as e:
        db.session.rollback()
        return {"message": f"Error: {str(e)}"}, 500
