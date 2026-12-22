from sqlalchemy import Boolean, Float, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from pgvector.sqlalchemy import Vector
from datetime import datetime
from sqlalchemy import Boolean, DateTime, Float, String, Text, func

class Base(DeclarativeBase):
    pass


class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(Text)
    university: Mapped[str] = mapped_column(String(200))
    difficulty_level: Mapped[str] = mapped_column(String(30))
    rating: Mapped[float] = mapped_column(Float)
    url: Mapped[str] = mapped_column(Text, unique=True)
    description: Mapped[str] = mapped_column(Text)
    skills: Mapped[str] = mapped_column(Text)

    course_format: Mapped[str] = mapped_column(String(50))
    is_free_to_audit: Mapped[bool] = mapped_column(Boolean)
    budget_tier: Mapped[str] = mapped_column(String(60))
    certification_offered: Mapped[bool] = mapped_column(Boolean)
    estimated_duration_hours: Mapped[float] = mapped_column(Float)
    time_commitment_tier: Mapped[str] = mapped_column(String(30))
    learning_mode: Mapped[str] = mapped_column(String(80))

    primary_domain: Mapped[str] = mapped_column(String(100))
    secondary_domain: Mapped[str | None] = mapped_column(String(100))

    embedding: Mapped[list[float] | None] = mapped_column(Vector(384))

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    hashed_password: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )