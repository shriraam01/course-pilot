import pandas as pd
from sqlalchemy import func, select

from app.db import SessionLocal
from app.models import Course

CSV_PATH = "data/courses.csv"

RENAME = {
    "Course Name": "name",
    "University": "university",
    "Difficulty Level": "difficulty_level",
    "Course Rating": "rating",
    "Course URL": "url",
    "Course Description": "description",
    "Skills": "skills",
}


def fix_university(name: str) -> str:
    name = name.replace("F'd'rale", "Fédérale").replace("sup'rieure", "supérieure")
    if name.startswith("cole"):
        name = "É" + name
    return name


def main():
    df = pd.read_csv(CSV_PATH).rename(columns=RENAME)
    df["university"] = df["university"].map(fix_university)

    records = []
    for row in df.to_dict("records"):
        # turn empty cells (NaN) into None so the database stores NULL
        records.append({k: (None if pd.isna(v) else v) for k, v in row.items()})

    with SessionLocal() as db:
        existing = db.execute(select(func.count(Course.id))).scalar()
        if existing:
            print(f"Table already has {existing} rows. Nothing loaded.")
            return
        db.add_all([Course(**r) for r in records])
        db.commit()
        print(f"Inserted {len(records)} courses.")


if __name__ == "__main__":
    main()