from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class Course:
    code: str
    duration: int
    students: frozenset[str]

    @property
    def student_list(self) -> str:
        return ", ".join(sorted(self.students))


@dataclass(frozen=True)
class Room:
    name: str
    capacity: int


@dataclass(frozen=True)
class ScheduledExam:
    course: Course
    slot: int
    room: Room


class DatasetError(ValueError):
    pass


def parse_dataset(text: str) -> tuple[list[Course], list[Room]]:
    section = None
    courses: list[Course] = []
    rooms: list[Room] = []

    for line_number, raw_line in enumerate(text.splitlines(), start=1):
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        lower = line.lower()
        if lower in {"courses:", "[courses]"}:
            section = "courses"
            continue
        if lower in {"rooms:", "[rooms]"}:
            section = "rooms"
            continue

        if section is None:
            raise DatasetError(f"Line {line_number}: add a COURSES: or ROOMS: section first.")

        parts = [part.strip() for part in line.split("|")]
        if section == "courses":
            if len(parts) != 3:
                raise DatasetError(
                    f"Line {line_number}: course rows must be CODE | DURATION_MINUTES | STUDENT_IDS."
                )
            code, duration_text, students_text = parts
            if not code:
                raise DatasetError(f"Line {line_number}: course code is required.")
            try:
                duration = int(duration_text)
            except ValueError as exc:
                raise DatasetError(f"Line {line_number}: duration must be a number.") from exc
            students = frozenset(
                student.strip()
                for student in students_text.replace(";", ",").split(",")
                if student.strip()
            )
            if not students:
                raise DatasetError(f"Line {line_number}: each course needs at least one student.")
            courses.append(Course(code=code, duration=duration, students=students))

        if section == "rooms":
            if len(parts) != 2:
                raise DatasetError(f"Line {line_number}: room rows must be ROOM_NAME | CAPACITY.")
            name, capacity_text = parts
            if not name:
                raise DatasetError(f"Line {line_number}: room name is required.")
            try:
                capacity = int(capacity_text)
            except ValueError as exc:
                raise DatasetError(f"Line {line_number}: capacity must be a number.") from exc
            rooms.append(Room(name=name, capacity=capacity))

    if not courses:
        raise DatasetError("No courses found.")
    if not rooms:
        raise DatasetError("No rooms found.")

    return courses, rooms


def courses_conflict(left: Course, right: Course) -> bool:
    return bool(left.students.intersection(right.students))


def generate_schedule(courses: Iterable[Course], rooms: Iterable[Room]) -> list[ScheduledExam]:
    course_list = sorted(courses, key=lambda course: (-len(course.students), course.code))
    room_list = sorted(rooms, key=lambda room: room.capacity)
    schedule: list[ScheduledExam] = []

    for course in course_list:
        fitting_rooms = [room for room in room_list if room.capacity >= len(course.students)]
        if not fitting_rooms:
            raise DatasetError(
                f"No room can fit {course.code}, which has {len(course.students)} students."
            )

        slot = 1
        while True:
            exams_in_slot = [exam for exam in schedule if exam.slot == slot]
            has_student_conflict = any(courses_conflict(course, exam.course) for exam in exams_in_slot)
            used_rooms = {exam.room.name for exam in exams_in_slot}
            available_room = next((room for room in fitting_rooms if room.name not in used_rooms), None)

            if not has_student_conflict and available_room is not None:
                schedule.append(ScheduledExam(course=course, slot=slot, room=available_room))
                break

            slot += 1

    return sorted(schedule, key=lambda exam: (exam.slot, exam.course.code))


def schedule_summary(schedule: Iterable[ScheduledExam]) -> dict[str, int]:
    schedule_list = list(schedule)
    return {
        "courses": len(schedule_list),
        "slots": len({exam.slot for exam in schedule_list}),
        "students": len({student for exam in schedule_list for student in exam.course.students}),
    }
