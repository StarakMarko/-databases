from extensions import db
from my_project.auth.domain.stories import Stories


class StoriesDAO:
    def get_all(self):
        return Stories.query.all()

    def get_by_id(self, _id):
        return Stories.query.get(_id)

    def create(self, data):
        s = Stories(**data)
        db.session.add(s)
        db.session.commit()
        return s

    def delete(self, _id):
        s = Stories.query.get(_id)
        if not s:
            return False
        db.session.delete(s)
        db.session.commit()
        return True

    def get_by_user(self, user_id):
        return (
            Stories.query.filter_by(user_id=user_id)
            .order_by(Stories.created_at.desc())
            .all()
        )
