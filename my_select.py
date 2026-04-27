from sqlalchemy import create_engine, func, select, cast, Numeric
from sqlalchemy.orm import sessionmaker

from db import DATABASE_URL
from models import Group, Student, Teacher, Subject, Grade

engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)


def select_1():
    """Top 5 students with the highest average grade across all subjects."""
    with Session() as session:
        stmt = (
            select(Student.name, func.round(cast(func.avg(Grade.grade), Numeric), 2).label("avg_grade"))
            .join(Grade, Student.id == Grade.student_id)
            .group_by(Student.id)
            .order_by(func.avg(Grade.grade).desc())
            .limit(5)
        )
        return session.execute(stmt).all()


def select_2(subject_name: str):
    """Student with the highest average grade in a specific subject."""
    with Session() as session:
        stmt = (
            select(Student.name, func.round(cast(func.avg(Grade.grade), Numeric), 2).label("avg_grade"))
            .join(Grade, Student.id == Grade.student_id)
            .join(Subject, Grade.subject_id == Subject.id)
            .where(Subject.name == subject_name)
            .group_by(Student.id)
            .order_by(func.avg(Grade.grade).desc())
            .limit(1)
        )
        return session.execute(stmt).first()


def select_3(subject_name: str):
    """Average grade in groups for a specific subject."""
    with Session() as session:
        stmt = (
            select(Group.name, func.round(cast(func.avg(Grade.grade), Numeric), 2).label("avg_grade"))
            .select_from(Group)
            .join(Student, Student.group_id == Group.id)
            .join(Grade, Grade.student_id == Student.id)
            .join(Subject, Grade.subject_id == Subject.id)
            .where(Subject.name == subject_name)
            .group_by(Group.id)
            .order_by(func.avg(Grade.grade).desc())
        )
        return session.execute(stmt).all()


def select_4():
    """Average grade across the entire grade table."""
    with Session() as session:
        stmt = select(func.round(cast(func.avg(Grade.grade), Numeric), 2))
        return session.execute(stmt).scalar()


def select_5(teacher_name: str):
    """Courses taught by a specific teacher."""
    with Session() as session:
        stmt = (
            select(Subject.name)
            .join(Teacher, Subject.teacher_id == Teacher.id)
            .where(Teacher.name == teacher_name)
        )
        return session.execute(stmt).scalars().all()


def select_6(group_name: str):
    """List of students in a specific group."""
    with Session() as session:
        stmt = (
            select(Student.name)
            .join(Group, Student.group_id == Group.id)
            .where(Group.name == group_name)
            .order_by(Student.name)
        )
        return session.execute(stmt).scalars().all()


def select_7(group_name: str, subject_name: str):
    """Grades of students in a specific group for a specific subject."""
    with Session() as session:
        stmt = (
            select(Student.name, Grade.grade, Grade.date_received)
            .join(Grade, Student.id == Grade.student_id)
            .join(Subject, Grade.subject_id == Subject.id)
            .join(Group, Student.group_id == Group.id)
            .where(Group.name == group_name, Subject.name == subject_name)
            .order_by(Student.name, Grade.date_received)
        )
        return session.execute(stmt).all()


def select_8(teacher_name: str):
    """Average grade given by a specific teacher across their subjects."""
    with Session() as session:
        stmt = (
            select(func.round(cast(func.avg(Grade.grade), Numeric), 2))
            .join(Subject, Grade.subject_id == Subject.id)
            .join(Teacher, Subject.teacher_id == Teacher.id)
            .where(Teacher.name == teacher_name)
        )
        return session.execute(stmt).scalar()


def select_9(student_name: str):
    """List of courses attended by a specific student."""
    with Session() as session:
        stmt = (
            select(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .join(Student, Grade.student_id == Student.id)
            .where(Student.name == student_name)
            .distinct()
        )
        return session.execute(stmt).scalars().all()


def select_10(student_name: str, teacher_name: str):
    """Courses a specific student takes from a specific teacher."""
    with Session() as session:
        stmt = (
            select(Subject.name)
            .join(Grade, Grade.subject_id == Subject.id)
            .join(Student, Grade.student_id == Student.id)
            .join(Teacher, Subject.teacher_id == Teacher.id)
            .where(Student.name == student_name, Teacher.name == teacher_name)
            .distinct()
        )
        return session.execute(stmt).scalars().all()


if __name__ == "__main__":
    print("=== Select 1: Top 5 students by average grade ===")
    for row in select_1():
        print(f"  {row.name}: {row.avg_grade}")

    print("\n=== Select 4: Overall average grade ===")
    print(f"  {select_4()}")

    # Demonstrate a few more with dynamic data from DB
    with Session() as session:
        first_teacher = session.execute(select(Teacher.name)).scalar()
        first_subject = session.execute(select(Subject.name)).scalar()
        first_group = session.execute(select(Group.name)).scalar()
        first_student = session.execute(select(Student.name)).scalar()

    print(f"\n=== Select 5: Courses by teacher '{first_teacher}' ===")
    print(f"  {select_5(first_teacher)}")

    print(f"\n=== Select 6: Students in group '{first_group}' ===")
    students_list = select_6(first_group)
    for s in students_list:
        print(f"  {s}")

    print(f"\n=== Select 2: Best student in '{first_subject}' ===")
    result = select_2(first_subject)
    if result:
        print(f"  {result.name}: {result.avg_grade}")

    print(f"\n=== Select 3: Average grade by group in '{first_subject}' ===")
    for row in select_3(first_subject):
        print(f"  {row.name}: {row.avg_grade}")

    print(f"\n=== Select 8: Average grade by teacher '{first_teacher}' ===")
    print(f"  {select_8(first_teacher)}")

    print(f"\n=== Select 9: Courses of student '{first_student}' ===")
    print(f"  {select_9(first_student)}")

    print(f"\n=== Select 10: Courses of '{first_student}' by '{first_teacher}' ===")
    print(f"  {select_10(first_student, first_teacher)}")
