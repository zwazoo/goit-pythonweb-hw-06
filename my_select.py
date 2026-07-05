from sqlalchemy import func

from db import SessionLocal, Student, Group, Subject, Mark


def select_1():
    """Top 5 students with the highest average grade across all subjects."""
    session = SessionLocal()
    try:
        result = (
            session.query(
                Student.fullname, func.round(func.avg(Mark.mark), 2).label("avg_mark")
            )
            .join(Mark, Mark.student_id == Student.id)
            .group_by(Student.id)
            .order_by(func.avg(Mark.mark).desc())
            .limit(5)
            .all()
        )
        return [
            {"student": r.fullname, "avg_mark": round(float(r.avg_mark), 2)}
            for r in result
        ]
    finally:
        session.close()


def select_2(subject_id: int):
    """Student with the highest average grade in a specific subject."""
    session = SessionLocal()
    try:
        result = (
            session.query(
                Student.fullname, func.round(func.avg(Mark.mark), 2).label("avg_mark")
            )
            .join(Mark, Mark.student_id == Student.id)
            .filter(Mark.subject_id == subject_id)
            .group_by(Student.id)
            .order_by(func.avg(Mark.mark).desc())
            .first()
        )
        return (
            {"student": result.fullname, "avg_mark": round(float(result.avg_mark), 2)}
            if result
            else None
        )
    finally:
        session.close()


def select_3(subject_id: int):
    """Average grade per group for a specific subject."""
    session = SessionLocal()
    try:
        result = (
            session.query(
                Group.name, func.round(func.avg(Mark.mark), 2).label("avg_mark")
            )
            .join(Student, Student.group_id == Group.id)
            .join(Mark, Mark.student_id == Student.id)
            .filter(Mark.subject_id == subject_id)
            .group_by(Group.id)
            .all()
        )
        return [
            {"group": r.name, "avg_mark": round(float(r.avg_mark), 2)} for r in result
        ]
    finally:
        session.close()


def select_4():
    """Overall average grade across all marks."""
    session = SessionLocal()
    try:
        result = session.query(func.round(func.avg(Mark.mark), 2)).scalar()
        return round(float(result), 2) if result is not None else None
    finally:
        session.close()


def select_5(teacher_id: int):
    """Subjects taught by a specific teacher."""
    session = SessionLocal()
    try:
        result = (
            session.query(Subject.name).filter(Subject.teacher_id == teacher_id).all()
        )
        return [r.name for r in result]
    finally:
        session.close()


def select_6(group_id: int):
    """List of students in a specific group."""
    session = SessionLocal()
    try:
        result = (
            session.query(Student.fullname)
            .filter(Student.group_id == group_id)
            .order_by(Student.fullname)
            .all()
        )
        return [r.fullname for r in result]
    finally:
        session.close()


def select_7(group_id: int, subject_id: int):
    """Grades of students in a specific group for a specific subject."""
    session = SessionLocal()
    try:
        result = (
            session.query(Student.fullname, Mark.mark, Mark.grade_date)
            .join(Mark, Mark.student_id == Student.id)
            .filter(Student.group_id == group_id, Mark.subject_id == subject_id)
            .order_by(Student.fullname)
            .all()
        )
        return [
            {"student": r.fullname, "mark": r.mark, "date": r.grade_date.isoformat()}
            for r in result
        ]
    finally:
        session.close()


def select_8(teacher_id: int):
    """Average grade given by a specific teacher across their subjects."""
    session = SessionLocal()
    try:
        result = (
            session.query(func.round(func.avg(Mark.mark), 2))
            .join(Subject, Subject.id == Mark.subject_id)
            .filter(Subject.teacher_id == teacher_id)
            .scalar()
        )
        return round(float(result), 2) if result is not None else None
    finally:
        session.close()


def select_9(student_id: int):
    """List of subjects attended by a specific student."""
    session = SessionLocal()
    try:
        result = (
            session.query(Subject.name)
            .join(Mark, Mark.subject_id == Subject.id)
            .filter(Mark.student_id == student_id)
            .distinct()
            .all()
        )
        return [r.name for r in result]
    finally:
        session.close()


def select_10(student_id: int, teacher_id: int):
    """Subjects that a specific teacher teaches to a specific student."""
    session = SessionLocal()
    try:
        result = (
            session.query(Subject.name)
            .join(Mark, Mark.subject_id == Subject.id)
            .filter(Mark.student_id == student_id, Subject.teacher_id == teacher_id)
            .distinct()
            .all()
        )
        return [r.name for r in result]
    finally:
        session.close()


if __name__ == "__main__":
    print("1. Top 5 students by avg grade:", select_1())
    print("2. Best student in subject 1:", select_2(1))
    print("3. Avg grade per group in subject 1:", select_3(1))
    print("4. Overall avg grade:", select_4())
    print("5. Subjects by teacher 3:", select_5(3))
    print("6. Students in group 1:", select_6(1))
    print("7. Grades in group 1, subject 1:", select_7(1, 1))
    print("8. Avg grade given by teacher 3:", select_8(3))
    print("9. Subjects attended by student 1:", select_9(1))
    print("10. Subjects teacher 3 teaches student 2:", select_10(3, 2))
