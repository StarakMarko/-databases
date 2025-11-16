from extensions import db
from sqlalchemy.orm import relationship


class PostMedia(db.Model):
    __tablename__ = "post_media"

    id = db.Column(db.Integer, primary_key=True)
    media_file = db.Column(db.LargeBinary)
    media_order = db.Column(db.Integer)
    file_type = db.Column(db.String(45))
    file_name = db.Column(db.String(45))

    post_id = db.Column(db.Integer, db.ForeignKey("post.id", ondelete="CASCADE"))
    post = relationship("Post", back_populates="media")

    def to_dict(self):
        return {
            "id": self.id,
            "media_file": self.media_file,
            "media_order": self.media_order,
            "file_type": self.file_type,
            "file_name": self.file_name,
            "post_id": self.post_id,
        }
