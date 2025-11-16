from extensions import db
from my_project.auth.domain.follow import Follow


class FollowDAO:
    def create(self, follower_id, following_id):
        f = Follow(follower_id=follower_id, following_id=following_id)
        db.session.add(f)
        db.session.commit()
        return f

    def delete(self, follower_id, following_id):
        f = Follow.query.get((follower_id, following_id))
        if not f:
            return False
        db.session.delete(f)
        db.session.commit()
        return True

    def get_followers(self, user_id):
        return Follow.query.filter_by(following_id=user_id).all()

    def get_following(self, user_id):
        return Follow.query.filter_by(follower_id=user_id).all()
