# Exam Schedule Generator
![Uploading Screenshot 2026-07-15 at 12.34.43 PM.png…]()



A simple web application for educational institutions to generate conflict-free examination schedules from a `.txt` dataset. The app checks student enrollments so a student is never assigned two exams in the same time slot.

## Important note about GitHub Pages

GitHub Pages can host static files only. It cannot run Django because Django needs a Python web server.

This project therefore includes two versions:

- `Django app`: use this locally or deploy it to a Python host such as Render, Railway, PythonAnywhere, or a VPS.
- `docs/index.html`: a static browser-only version that can be hosted on GitHub Pages at `https://your-username.github.io/your-repository/`.

## Dataset format

Create a `.txt` file like this:

```txt
COURSES:
CS101 | 120 | S1, S2, S3, S4
MA101 | 90  | S3, S5, S6
PH101 | 90  | S1, S7, S8
EN101 | 60  | S2, S5

ROOMS:
Hall A | 4
Hall B | 3
Lab 1  | 2
```

Course rows use:

```txt
COURSE_CODE | EXAM_DURATION_IN_MINUTES | STUDENT_ID_1, STUDENT_ID_2
```

Room rows use:

```txt
ROOM_NAME | ROOM_CAPACITY
```

## Run the Django app locally

1. Install Python from <https://www.python.org/downloads/>.
2. Open a terminal inside this folder.
3. Create a virtual environment:

```powershell
python -m venv .venv
```

4. Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

5. Install Django:

```powershell
pip install -r requirements.txt
```

6. Start the website:

```powershell
python manage.py runserver
```

7. Open:

```txt
http://127.0.0.1:8000/
```

8. Upload `sample_dataset.txt` and click **Generate Schedule**.

## Host the static version on GitHub Pages

1. Create a GitHub repository.
2. Upload all project files to the repository.
3. Go to the repository **Settings**.
4. Open **Pages**.
5. Under **Build and deployment**, choose **Deploy from a branch**.
6. Select your main branch and choose the `/docs` folder.
7. Save.
8. After GitHub finishes publishing, open:

```txt
https://surajjha5911.github.io/exam_scheduler_django/```

## How scheduling works

The scheduler sorts courses by enrollment size and assigns each course to the earliest possible slot. A course can be placed in a slot only when:

- none of its students already have an exam in that slot
- a room with enough capacity is free in that slot

This greedy method is simple, fast, and good for a student project or prototype. For very large universities, you may later replace it with a stronger optimization method.

## Main files

- `scheduler/scheduling.py`: dataset parsing and scheduling algorithm
- `scheduler/views.py`: Django upload page logic
- `scheduler/templates/scheduler/index.html`: Django page
- `scheduler/static/scheduler/style.css`: Django styling
- `docs/index.html`: GitHub Pages-compatible static version
- `sample_dataset.txt`: sample upload file
