from extensions import db


class Follow(db.Model):
    __tablename__ = "follow"

    follower_id = db.Column(
        db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), primary_key=True
    )
    following_id = db.Column(
        db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), primary_key=True
    )

    follower = db.relationship(
        "User", foreign_keys=[follower_id], back_populates="following"
    )
    following = db.relationship(
        "User", foreign_keys=[following_id], back_populates="followers"
    )

    def to_dict(self):
        return {
            "follower_id": self.follower_id,
            "following_id": self.following_id,
        }
