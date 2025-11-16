from extensions import db
from my_project.auth.domain.post_comment import PostComment


class PostCommentDAO:
    def get_all(self):
        return PostComment.query.all()

    def get_by_id(self, _id):
        return PostComment.query.get(_id)

    def create(self, data):
        c = PostComment(**data)
        db.session.add(c)
        db.session.commit()
        return c

    def delete(self, _id):
        c = PostComment.query.get(_id)
        if not c:
            return False
        db.session.delete(c)
        db.session.commit()
        return True

    def get_by_post(self, post_id):
        return (
            PostComment.query.filter_by(post_id=post_id)
            .order_by(PostComment.date.asc())
            .all()
        )
