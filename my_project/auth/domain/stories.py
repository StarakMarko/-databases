from extensions import db
from sqlalchemy.orm import relationship


class Stories(db.Model):
    __tablename__ = "stories"

    id = db.Column(db.Integer, primary_key=True)
    created_at = db.Column(db.DateTime, nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)

    user_id = db.Column(
        db.Integer, db.ForeignKey("user.id", ondelete="CASCADE"), nullable=False
    )
    user = relationship("User", back_populates="stories")

    def to_dict(self, with_relations=False):
        result = {
            "id": self.id,
            "created_at": self.created_at,
            "expires_at": self.expires_at,
            "user_id": self.user_id,
        }

        if with_relations:
            result["user"] = (
                self.user.to_dict() if getattr(self, "user", None) else None
            )

        return result
