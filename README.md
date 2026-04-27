# University Database — Python Web HW06

**Author:** Nazar Kovalchuk

A PostgreSQL database for managing university data — students, groups, teachers, subjects, and grades. Built with SQLAlchemy ORM, Alembic migrations, Faker seed data, and 10 analytical queries.

## Prerequisites

- Python 3.12+
- Docker
- Git

## Quick Start

### 1. Start PostgreSQL in Docker

```bash
docker run --name postgres-hw6 -p 5434:5432 -e POSTGRES_PASSWORD=mysecretpassword -d postgres
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
alembic upgrade head
```

### 5. Seed the database with random data

```bash
python seed.py
```

This populates the database with:
- 3 groups
- 3–5 teachers
- 5–8 subjects
- 30–50 students
- Up to 20 grades per student across all subjects

### 6. Run analytical queries

```bash
python my_select.py
```

This executes all 10 queries and prints the results.

## Project Structure

```
├── alembic/                  # Alembic migration files
│   ├── versions/             # Migration revisions
│   └── env.py                # Alembic environment config
├── alembic.ini               # Alembic settings
├── db.py                     # Database connection (engine, session, Base)
├── models.py                 # SQLAlchemy ORM models
├── seed.py                   # Data generation with Faker
├── my_select.py              # 10 analytical queries (select_1 – select_10)
└── README.md
```

## Database Schema

| Table       | Columns                                    | Relationships                     |
|-------------|--------------------------------------------|-----------------------------------|
| `groups`    | id, name                                   | has many students                 |
| `students`  | id, name, group_id                         | belongs to group, has many grades |
| `teachers`  | id, name                                   | has many subjects                 |
| `subjects`  | id, name, teacher_id                       | belongs to teacher, has many grades |
| `grades`    | id, student_id, subject_id, grade, date    | belongs to student and subject    |

## Queries Overview

| Function    | Description                                                    |
|-------------|----------------------------------------------------------------|
| `select_1`  | Top 5 students by average grade (all subjects)                 |
| `select_2`  | Student with highest average grade in a specific subject       |
| `select_3`  | Average grade in each group for a specific subject             |
| `select_4`  | Overall average grade across all grades                        |
| `select_5`  | List of subjects taught by a specific teacher                  |
| `select_6`  | List of students in a specific group                           |
| `select_7`  | Grades of students in a specific group for a specific subject  |
| `select_8`  | Average grade given by a specific teacher                      |
| `select_9`  | List of subjects a specific student is enrolled in             |
| `select_10` | Subjects a specific student takes from a specific teacher      |

## Stopping the Database

```bash
docker stop postgres-hw6
```

To start again later:

```bash
docker start postgres-hw6
```

To remove the container entirely:

```bash
docker rm -f postgres-hw6
```
