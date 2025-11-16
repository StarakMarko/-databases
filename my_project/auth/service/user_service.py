from my_project.auth.dao.user_dao import UserDAO
from my_project.auth.dao.follow_dao import FollowDAO


class UserService:
    def __init__(self):
        self.dao = UserDAO()
        self.follow_dao = FollowDAO()

    def list(self):
        return self.dao.get_all()

    def get(self, _id):
        return self.dao.get_by_id(_id)

    def create(self, data):
        return self.dao.create(data)

    def update(self, _id, data):
        return self.dao.update(_id, data)

    def delete(self, _id):
        return self.dao.delete(_id)

    def followers(self, user_id):
        return self.dao.get_followers(user_id)

    def following(self, user_id):
        return self.dao.get_following(user_id)

    def follow(self, follower_id, following_id):
        return self.follow_dao.create(follower_id, following_id)

    def unfollow(self, follower_id, following_id):
        return self.follow_dao.delete(follower_id, following_id)
