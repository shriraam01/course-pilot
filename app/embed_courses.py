from sentence_transformers import SentenceTransformer
from sqlalchemy import select

from app.db import SessionLocal
from app.models import Course

MODEL_NAME = "all-MiniLM-L6-v2"
BATCH_SIZE = 64


def course_text(c: Course) -> str:
    return f"{c.name}. {c.description}"


def main():
    model = SentenceTransformer(MODEL_NAME)
    model.max_seq_length = 256

    with SessionLocal() as db:
        courses = db.scalars(
            select(Course).where(Course.embedding.is_(None)).order_by(Course.id)
        ).all()
        print(f"{len(courses)} courses need embeddings.")

        for i in range(0, len(courses), BATCH_SIZE):
            batch = courses[i : i + BATCH_SIZE]
            vectors = model.encode(
                [course_text(c) for c in batch],
                normalize_embeddings=True,
            )
            for course, vec in zip(batch, vectors):
                course.embedding = vec.tolist()
            db.commit()
            print(f"Done {i + len(batch)} / {len(courses)}")


if __name__ == "__main__":
    main()