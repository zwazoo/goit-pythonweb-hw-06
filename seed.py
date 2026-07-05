import random
from datetime import date, timedelta

from faker import Faker

from db import SessionLocal, Group, Student, Teacher, Subject, Mark

fake = Faker()

N_GROUPS = 3
N_TEACHERS = 5
N_SUBJECTS = 8
N_STUDENTS = 50
MAX_MARKS_PER_STUDENT = 20


def random_date(start_year: int = 2025) -> date:
    start = date(start_year, 9, 1)
    end = date(start_year + 1, 6, 30)
    return start + timedelta(days=random.randint(0, (end - start).days))


def seed() -> None:
    session = SessionLocal()
    try:
        groups = [Group(name=f"Group-{i+1}") for i in range(N_GROUPS)]
        session.add_all(groups)
        session.flush()

        teachers = [Teacher(fullname=fake.name()) for _ in range(N_TEACHERS)]
        session.add_all(teachers)
        session.flush()

        subjects = [
            Subject(name=fake.job(), teacher_id=random.choice(teachers).id)
            for _ in range(N_SUBJECTS)
        ]
        session.add_all(subjects)
        session.flush()

        students = [
            Student(fullname=fake.name(), group_id=random.choice(groups).id)
            for _ in range(N_STUDENTS)
        ]
        session.add_all(students)
        session.flush()

        marks = []
        for student in students:
            subjects_sample = random.sample(
                subjects, k=min(len(subjects), MAX_MARKS_PER_STUDENT)
            )
            for subject in subjects_sample:
                marks.append(
                    Mark(
                        student_id=student.id,
                        subject_id=subject.id,
                        mark=random.randint(1, 12),
                        grade_date=random_date(),
                    )
                )
        session.add_all(marks)

        session.commit()
        print(
            f"Seeded: {N_GROUPS} groups, {N_TEACHERS} teachers, "
            f"{N_SUBJECTS} subjects, {N_STUDENTS} students, {len(marks)} marks."
        )
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


if __name__ == "__main__":
    seed()
