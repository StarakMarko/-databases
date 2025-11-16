from my_project.auth.dao.stories_dao import StoriesDAO


class StoriesService:
    def __init__(self):
        self.dao = StoriesDAO()

    def list(self):
        return self.dao.get_all()

    def get(self, _id):
        return self.dao.get_by_id(_id)

    def create(self, data):
        return self.dao.create(data)

    def delete(self, _id):
        return self.dao.delete(_id)

    def get_by_user(self, user_id):
        return self.dao.get_by_user(user_id)
