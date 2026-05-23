from typing import TYPE_CHECKING, Optional
from flask_login import UserMixin
from app import db
import sqlalchemy as sa
import sqlalchemy.orm as so

if TYPE_CHECKING:
    from app.models.posts_model import Posts
    from app.models.profile_model import ProfileDB

class LoginsDB(db.Model, UserMixin):
    __tablename__ = 'logins_db'

    __table_args__ = (
        sa.UniqueConstraint('username_db', name='uq_logins_username'),
    )

    id: so.Mapped[int] = so.mapped_column(primary_key=True)
    login_db: so.Mapped[str] = so.mapped_column(sa.String(50))
    username_db: so.Mapped[str] = so.mapped_column(sa.String(30), nullable=False)
    description_db: so.Mapped[str] = so.mapped_column(sa.String(255), nullable=True)
    password_db: so.Mapped[Optional[str]] = so.mapped_column(sa.String(255))
    salt_db: so.Mapped[bytes] = so.mapped_column(sa.LargeBinary, nullable=False)

    posts: so.Mapped[list["Posts"]] = so.relationship(back_populates="author_rel", cascade="all, delete-orphan")
    profile: so.Mapped["ProfileDB"] = so.relationship(back_populates="author_rel", cascade="all, delete-orphan", uselist=False)

