from extensions import db
from my_project.auth.domain.post_media import PostMedia


class PostMediaDAO:
    def get_all(self):
        return PostMedia.query.all()

    def get_by_id(self, _id):
        return PostMedia.query.get(_id)

    def create(self, data):
        m = PostMedia(**data)
        db.session.add(m)
        db.session.commit()
        return m

    def delete(self, _id):
        m = PostMedia.query.get(_id)
        if not m:
            return False
        db.session.delete(m)
        db.session.commit()
        return True

    def get_by_post(self, post_id):
        return (
            PostMedia.query.filter_by(post_id=post_id)
            .order_by(PostMedia.media_order)
            .all()
        )
