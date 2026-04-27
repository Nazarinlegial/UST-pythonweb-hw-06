import random
from datetime import datetime, timedelta

from faker import Faker
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from db import DATABASE_URL
from models import Group, Student, Teacher, Subject, Grade

fake = Faker("uk_UA")
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()


def seed():
    # Groups
    groups_data = ["AD-101", "AD-102", "AD-103"]
    groups = [Group(name=name) for name in groups_data]
    session.add_all(groups)
    session.flush()

    # Teachers
    teachers = []
    for _ in range(random.randint(3, 5)):
        teachers.append(Teacher(name=fake.name()))
    session.add_all(teachers)
    session.flush()

    # Subjects
    subjects_data = [
        "Математика", "Фізика", "Хімія", "Історія",
        "Філософія", "Англійська мова", "Інформатика", "Біологія",
    ]
    subjects = []
    for name in random.sample(subjects_data, random.randint(5, 8)):
        subjects.append(Subject(name=name, teacher_id=random.choice(teachers).id))
    session.add_all(subjects)
    session.flush()

    # Students
    students = []
    for _ in range(random.randint(30, 50)):
        group = random.choice(groups)
        students.append(Student(name=fake.name(), group_id=group.id))
    session.add_all(students)
    session.flush()

    # Grades — up to 20 per student across all subjects
    base_date = datetime(2024, 9, 1)
    for student in students:
        num_grades = random.randint(10, 20)
        chosen_subjects = random.choices(subjects, k=num_grades)
        for subject in chosen_subjects:
            grade_value = round(random.uniform(60, 100), 1)
            date_received = base_date + timedelta(
                days=random.randint(0, 270),
                hours=random.randint(8, 18),
                minutes=random.randint(0, 59),
            )
            session.add(Grade(
                student_id=student.id,
                subject_id=subject.id,
                grade=grade_value,
                date_received=date_received,
            ))

    session.commit()
    print("Database seeded successfully!")
    print(f"  Groups: {len(groups)}")
    print(f"  Teachers: {len(teachers)}")
    print(f"  Subjects: {len(subjects)}")
    print(f"  Students: {len(students)}")


if __name__ == "__main__":
    seed()
    session.close()
