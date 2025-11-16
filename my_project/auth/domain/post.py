from sqlalchemy.orm import relationship

from extensions import db


class Post(db.Model):
    __tablename__ = "post"

    id = db.Column(db.Integer, primary_key=True)
    caption = db.Column(db.String(150))
    date = db.Column(db.DateTime, nullable=False)

    user_id = db.Column(
        db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), nullable=False
    )
    user = relationship("User", back_populates="posts")

    # post_media 1:M
    media = relationship("PostMedia", back_populates="post", cascade="all, delete")

    # post_comment 1:M
    comments = relationship("PostComment", back_populates="post", cascade="all, delete")

    # M:M Post -> User through PostComment
    comment_users = relationship("User", secondary="post_comment", viewonly=True)

    def to_dict(self, with_relations=False):
        result = {
            "id": self.id,
            "caption": self.caption,
            "date": self.date,
            "user_id": self.user_id,
        }

        if with_relations:
            result["media"] = [m.to_dict() for m in self.media]
            result["comments"] = [c.to_dict() for c in self.comments]

            # commenters: unique users who commented on this post
            commenters = []
            seen = set()
            for c in self.comments:
                u = getattr(c, "user", None)
                if u and u.id not in seen:
                    commenters.append(u.to_dict())
                    seen.add(u.id)
            result["commenting_users"] = commenters

        return result
