from sqlalchemy.orm import Session

from app.modules.schedule.models import Attendance, Day, Grade, TimeTable, Week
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


def get_all_weeks(db: Session):
    return db.query(Week).all()


def get_week_by_id(db: Session, week_id: int):
    return db.get(Week, week_id)


def create_week(db: Session, data: WeekCreate):
    week = Week(group_id=data.group_id, name=data.name)
    db.add(week)
    db.commit()
    db.refresh(week)
    return week


def delete_week(db: Session, week: Week):
    db.delete(week)
    db.commit()


def get_all_days(db: Session):
    return db.query(Day).all()


def get_day_by_id(db: Session, day_id: int):
    return db.get(Day, day_id)


def create_day(db: Session, data: DayCreate):
    day = Day(week_id=data.week_id, data=data.data, type=data.type)
    db.add(day)
    db.commit()
    db.refresh(day)
    return day


def delete_day(db: Session, day: Day):
    db.delete(day)
    db.commit()


def get_all_timetable(db: Session):
    return db.query(TimeTable).all()


def get_timetable_by_id(db: Session, item_id: int):
    return db.get(TimeTable, item_id)


def create_timetable(db: Session, data: TimeTableCreate):
    item = TimeTable(
        start_time=data.start_time,
        end_time=data.end_time,
        type=data.type,
        day=data.day,
        group=data.group,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_timetable(db: Session, item: TimeTable, data: TimeTableUpdate):
    if data.start_time is not None:
        item.start_time = data.start_time
    if data.end_time is not None:
        item.end_time = data.end_time
    if data.type is not None:
        item.type = data.type
    db.commit()
    db.refresh(item)
    return item


def delete_timetable(db: Session, item: TimeTable):
    db.delete(item)
    db.commit()


def get_all_attendance(db: Session):
    return db.query(Attendance).all()


def get_attendance_by_id(db: Session, item_id: int):
    return db.get(Attendance, item_id)


def create_attendance(db: Session, data: AttendanceCreate):
    item = Attendance(
        student=data.student,
        day=data.day,
        exists=data.exists,
        late=data.late,
        comment=data.comment,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def update_attendance(db: Session, item: Attendance, data: AttendanceUpdate):
    if data.exists is not None:
        item.exists = data.exists
    if data.late is not None:
        item.late = data.late
    if data.comment is not None:
        item.comment = data.comment
    db.commit()
    db.refresh(item)
    return item


def delete_attendance(db: Session, item: Attendance):
    db.delete(item)
    db.commit()


def get_all_grades(db: Session):
    return db.query(Grade).all()


def get_grade_by_id(db: Session, grade_id: int):
    return db.get(Grade, grade_id)


def create_grade(db: Session, data: GradeCreate):
    grade = Grade(student=data.student, day_id=data.day_id, score=data.score)
    db.add(grade)
    db.commit()
    db.refresh(grade)
    return grade


def update_grade(db: Session, grade: Grade, data: GradeUpdate):
    grade.score = data.score
    db.commit()
    db.refresh(grade)
    return grade


def delete_grade(db: Session, grade: Grade):
    db.delete(grade)
    db.commit()
