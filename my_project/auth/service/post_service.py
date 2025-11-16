from my_project.auth.dao.post_dao import PostDAO
from my_project.auth.dao.post_media_dao import PostMediaDAO
from my_project.auth.dao.post_comment_dao import PostCommentDAO


class PostService:
    def __init__(self):
        self.dao = PostDAO()
        self.media_dao = PostMediaDAO()
        self.comment_dao = PostCommentDAO()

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

    def get_by_user(self, user_id):
        return self.dao.get_by_user(user_id)

    def add_media(self, data):
        return self.media_dao.create(data)

    def get_media(self, post_id):
        return self.media_dao.get_by_post(post_id)

    def add_comment(self, data):
        return self.comment_dao.create(data)

    def get_comments(self, post_id):
        return self.comment_dao.get_by_post(post_id)

    def get_commenting_users(self, post_id):
        """Return a list of unique User objects who commented on the given post."""
        comments = self.comment_dao.get_by_post(post_id)
        users = []
        seen = set()
        for c in comments:
            u = getattr(c, "user", None)
            if u and u.id not in seen:
                users.append(u)
                seen.add(u.id)
        return users
