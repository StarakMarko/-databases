from extensions import db
from sqlalchemy.orm import relationship


class PostComment(db.Model):
    __tablename__ = "post_comment"

    id = db.Column(db.Integer, primary_key=True)
    comment = db.Column(db.Text)
    date = db.Column(db.DateTime, nullable=False)

    post_id = db.Column(
        db.Integer, db.ForeignKey("post.id", ondelete="CASCADE"), nullable=False
    )
    user_id = db.Column(
        db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), nullable=False
    )

    post = relationship("Post", back_populates="comments")
    user = relationship("User")

    def to_dict(self):
        return {
            "id": self.id,
            "comment": self.comment,
            "date": self.date,
            "post_id": self.post_id,
            "user_id": self.user_id,
        }
