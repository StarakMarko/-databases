from extensions import db
from my_project.auth.domain.post import Post


class PostDAO:
    def get_all(self):
        return Post.query.order_by(Post.date.desc()).all()

    def get_by_id(self, _id):
        return Post.query.get(_id)

    def create(self, data):
        p = Post(**data)
        db.session.add(p)
        db.session.commit()
        return p

    def update(self, _id, data):
        p = Post.query.get(_id)
        if not p:
            return None
        for k, v in data.items():
            setattr(p, k, v)
        db.session.commit()
        return p

    def delete(self, _id):
        p = Post.query.get(_id)
        if not p:
            return False
        db.session.delete(p)
        db.session.commit()
        return True

    def get_by_user(self, user_id):
        return Post.query.filter_by(user_id=user_id).order_by(Post.date.desc()).all()
