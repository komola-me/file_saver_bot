from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import String, Integer, ForeignKey, BigInteger
from app.database import Base
from typing import Optional
from sqlalchemy import UniqueConstraint
from sqlalchemy import Enum as SQLAlchemyEnum
import enum

class FileType(enum.Enum):
    DOCUMENT = "document"
    PHOTO = "photo"
    VIDEO = "video"
    AUDIO = "audio"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True, nullable=False)
    username: Mapped[Optional[str]] = mapped_column(String(255))
    first_name: Mapped[None | str] = mapped_column(String(100), nullable=True)
    last_name: Mapped[None | str] = mapped_column(String(100), nullable=True)

    files: Mapped[list["File"]] = relationship("File", back_populates="user", cascade="all, delete-orphan")
    categories: Mapped[list["Category"]] = relationship("Category", back_populates="user", cascade="all, delete-orphan")


class Category(Base):
    __tablename__ = "categories"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )

    files: Mapped[list["File"]] = relationship("File", back_populates="category")
    user: Mapped["User"] = relationship("User", back_populates="categories")

    __table_args__ = (
        UniqueConstraint("user_id", "name", name="uq_user_category"),
    )


class File(Base):
    __tablename__ = "files"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    tg_file_id: Mapped[str] = mapped_column(String(255), nullable=False)
    file_name: Mapped[str] = mapped_column(String(255))
    file_type: Mapped[FileType] = mapped_column(SQLAlchemyEnum(FileType, name="filetype", create_type=False))
    file_path: Mapped[str] = mapped_column(String(500), default="tg_storage")
    file_size: Mapped[int] = mapped_column(Integer, nullable=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)

    user: Mapped["User"] = relationship("User", back_populates="files")
    category: Mapped["Category"] = relationship("Category", back_populates="files")
