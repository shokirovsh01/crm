from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.modules.courses.public import get_group_by_id
from app.modules.schedule import repository
from app.modules.schedule.schemas import (
    AttendanceCreate,
    AttendanceUpdate,
    DayCreate,
    GradeCreate,
    GradeUpdate,
    TimeTableCreate,
    TimeTableUpdate,
    WeekCreate,
)
from app.modules.users.public import get_user_by_id


def list_weeks(db: Session):
    return repository.get_all_weeks(db)


def get_week(db: Session, week_id: int):
    week = repository.get_week_by_id(db, week_id)
    if not week:
        raise HTTPException(status_code=404, detail="Неделя не найдена")
    return week


def create_week(db: Session, data: WeekCreate):
    if not get_group_by_id(db, data.group_id):
        raise HTTPException(status_code=404, detail="Группа не найдена")
    return repository.create_week(db, data)


def remove_week(db: Session, week_id: int):
    week = get_week(db, week_id)
    repository.delete_week(db, week)
    return {"deleted": True}


def list_days(db: Session):
    return repository.get_all_days(db)


def get_day(db: Session, day_id: int):
    day = repository.get_day_by_id(db, day_id)
    if not day:
        raise HTTPException(status_code=404, detail="День не найден")
    return day


def create_day(db: Session, data: DayCreate):
    get_week(db, data.week_id)
    return repository.create_day(db, data)


def remove_day(db: Session, day_id: int):
    day = get_day(db, day_id)
    repository.delete_day(db, day)
    return {"deleted": True}


def list_timetable(db: Session):
    return repository.get_all_timetable(db)


def validate_time(start, end):
    if not start or not end or start.tzinfo or end.tzinfo or start >= end:
        raise HTTPException(422, "Укажите местное время окончания позже начала")


def create_timetable(db: Session, data: TimeTableCreate):
    day = get_day(db, data.day)
    if day.week.group_id != data.group:
        raise HTTPException(422, "День относится к другой группе")
    validate_time(data.start_time, data.end_time)
    return repository.create_timetable(db, data)


def update_timetable(db: Session, item_id: int, data: TimeTableUpdate):
    item = repository.get_timetable_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Запись расписания не найдена")
    values = data.model_dump(exclude_unset=True)
    validate_time(values.get("start_time", item.start_time), values.get("end_time", item.end_time))
    return repository.update_timetable(db, item, data)


def remove_timetable(db: Session, item_id: int):
    item = repository.get_timetable_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Запись расписания не найдена")
    repository.delete_timetable(db, item)
    return {"deleted": True}


def list_attendance(db: Session):
    return repository.get_all_attendance(db)


def create_attendance(db: Session, data: AttendanceCreate):
    if not get_user_by_id(db, data.student):
        raise HTTPException(status_code=404, detail="Студент не найден")
    get_day(db, data.day)
    return repository.create_attendance(db, data)


def update_attendance(db: Session, item_id: int, data: AttendanceUpdate):
    item = repository.get_attendance_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Запись посещаемости не найдена")
    return repository.update_attendance(db, item, data)


def remove_attendance(db: Session, item_id: int):
    item = repository.get_attendance_by_id(db, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Запись посещаемости не найдена")
    repository.delete_attendance(db, item)
    return {"deleted": True}


def list_grades(db: Session):
    return repository.get_all_grades(db)


def create_grade(db: Session, data: GradeCreate):
    if not get_user_by_id(db, data.student):
        raise HTTPException(status_code=404, detail="Студент не найден")
    get_day(db, data.day_id)
    return repository.create_grade(db, data)


def update_grade(db: Session, grade_id: int, data: GradeUpdate):
    grade = repository.get_grade_by_id(db, grade_id)
    if not grade:
        raise HTTPException(status_code=404, detail="Оценка не найдена")
    return repository.update_grade(db, grade, data)


def remove_grade(db: Session, grade_id: int):
    grade = repository.get_grade_by_id(db, grade_id)
    if not grade:
        raise HTTPException(status_code=404, detail="Оценка не найдена")
    repository.delete_grade(db, grade)
    return {"deleted": True}
