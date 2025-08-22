from sqlalchemy import String, Integer, Column, BOOLEAN, TIMESTAMP, text, ForeignKey

from .database import Base

class Posts(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    content = Column(String, nullable=False)
    published = Column(BOOLEAN, nullable=False, server_default=text("true"))
    created_at = Column( TIMESTAMP(timezone=True),     # tells SQLAlchemy to use TIMESTAMPTZ
    nullable=False,
    server_default=text("NOW()")  # PostgreSQL will auto-fill with current timestamp
    )
    updated_at = Column(
    TIMESTAMP(timezone=True),
    nullable=False,
    server_default=text("NOW()"),  # initial value
    server_onupdate=text("NOW()")  # auto-update on update
    )
    user_id = Column( Integer, ForeignKey(column="users.id", ondelete="CASCADE"), nullable=False)


class Users(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    email = Column(String, nullable=False, unique=True)
    password = Column(String, nullable=False)
    name = Column(String)
    created_at = Column( TIMESTAMP(timezone=True),     # tells SQLAlchemy to use TIMESTAMPTZ
    nullable=False,
    server_default=text("NOW()")  # PostgreSQL will auto-fill with current timestamp
    )