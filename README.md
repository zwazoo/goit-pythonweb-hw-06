# University DB — SQLAlchemy

PostgreSQL database with SQLAlchemy ORM and Alembic migrations.

## Schema

| Table      | Description                              |
| ---------- | ---------------------------------------- |
| `groups`   | Student groups                           |
| `teachers` | Teachers                                 |
| `subjects` | Subjects with assigned teacher           |
| `students` | Students assigned to a group             |
| `marks`    | Grades per student per subject with date |

## Setup

1. Copy config and fill in your credentials:

   ```bash
   cp config.example.ini config.ini
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Apply migrations:

   ```bash
   alembic upgrade head
   ```

4. Seed the database:
   ```bash
   python seed.py
   ```

## Queries

`my_select.py` contains 10 queries:

| Function                            | Description                             |
| ----------------------------------- | --------------------------------------- |
| `select_1()`                        | Top 5 students by average grade         |
| `select_2(subject_id)`              | Best student in a subject               |
| `select_3(subject_id)`              | Average grade per group in a subject    |
| `select_4()`                        | Overall average grade                   |
| `select_5(teacher_id)`              | Subjects taught by a teacher            |
| `select_6(group_id)`                | Students in a group                     |
| `select_7(group_id, subject_id)`    | Grades in a group for a subject         |
| `select_8(teacher_id)`              | Average grade given by a teacher        |
| `select_9(student_id)`              | Subjects attended by a student          |
| `select_10(student_id, teacher_id)` | Subjects a teacher teaches to a student |

```bash
python my_select.py
```
