from sqlalchemy.orm import relationship

from extensions import db


class User(db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(60), unique=True, nullable=False)
    password = db.Column(db.String(45), nullable=False)
    display_name = db.Column(db.String(60))

    # M:1 → Posts
    posts = relationship("Post", back_populates="user", cascade="all, delete")

    # M:1 → Stories
    stories = relationship("Stories", back_populates="user", cascade="all, delete")

    # M:M self → Follow
    followers = relationship(
        "Follow", foreign_keys="Follow.following_id", back_populates="following"
    )

    following = relationship(
        "Follow", foreign_keys="Follow.follower_id", back_populates="follower"
    )

    # M:M User -> Post through PostComment
    commented_posts = relationship("Post", secondary="post_comment", viewonly=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "display_name": self.display_name,
        }
