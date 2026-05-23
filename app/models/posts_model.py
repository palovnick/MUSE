from datetime import datetime
from app import db
import sqlalchemy as sa
import sqlalchemy.orm as so

class Posts(db.Model):
    __tablename__ = 'posts'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    title_db: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=False)
    pic_db: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=True)
    vid_db: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=True)
    aud_db: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=True)
    text_db: so.Mapped[str] = so.mapped_column(sa.String(255))
    date: so.Mapped[datetime] = so.mapped_column(sa.DateTime, nullable=False)

    author: so.Mapped[str] = so.mapped_column(
        sa.ForeignKey("logins_db.username_db", onupdate="CASCADE"),
        nullable=False
    )

    author_rel: so.Mapped["LoginsDB"] = so.relationship(back_populates="posts")
