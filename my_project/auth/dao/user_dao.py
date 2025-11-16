from extensions import db
from my_project.auth.domain.user import User


class UserDAO:
    def get_all(self):
        return User.query.all()

    def get_by_id(self, _id):
        return User.query.get(_id)

    def create(self, data):
        u = User(**data)
        db.session.add(u)
        db.session.commit()
        return u

    def update(self, _id, data):
        u = User.query.get(_id)
        if not u:
            return None
        for k, v in data.items():
            setattr(u, k, v)
        db.session.commit()
        return u

    def delete(self, _id):
        u = User.query.get(_id)
        if not u:
            return False
        db.session.delete(u)
        db.session.commit()
        return True

    def get_followers(self, user_id):
        from ..domain.follow import Follow

        return Follow.query.filter_by(following_id=user_id).all()

    def get_following(self, user_id):
        from ..domain.follow import Follow

        return Follow.query.filter_by(follower_id=user_id).all()
