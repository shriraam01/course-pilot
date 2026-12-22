from sqlalchemy import select

from app.db import SessionLocal
from app.models import Course

with SessionLocal() as db:
    target = db.scalars(
        select(Course).where(Course.name.ilike("%Python Data Structures%"))
    ).first()
    print("Course:", target.name, "-", target.university, "\n")

    nearest = db.scalars(
        select(Course)
        .where(Course.id != target.id)
        .order_by(Course.embedding.cosine_distance(target.embedding))
        .limit(5)
    ).all()
    for c in nearest:
        print("-", c.name, "|", c.university)