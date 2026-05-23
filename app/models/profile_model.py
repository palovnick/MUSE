from flask_login import UserMixin
from app import db
import sqlalchemy as sa
import sqlalchemy.orm as so

class ProfileDB(db.Model, UserMixin):
    __tablename__ = 'profiles_db'

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    avatar_db: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=True)

    author: so.Mapped[str] = so.mapped_column(
        sa.ForeignKey("logins_db.username_db", onupdate="CASCADE"),
        nullable=False
    )

    author_rel: so.Mapped["LoginsDB"] = so.relationship(back_populates="profile")