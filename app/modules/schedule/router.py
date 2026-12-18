from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.modules.schedule import service
from app.modules.schedule.schemas import (
    AttendanceCreate,
    AttendanceOut,
    AttendanceUpdate,
    DayCreate,
    DayOut,
    GradeCreate,
    GradeOut,
    GradeUpdate,
    TimeTableCreate,
    TimeTableOut,
    TimeTableUpdate,
    WeekCreate,
    WeekOut,
)
from app.shared.database import get_db

router = APIRouter(tags=["Schedule, Attendance & Grades"])


@router.get("/weeks", response_model=list[WeekOut])
def list_weeks(db: Session = Depends(get_db)):
    return service.list_weeks(db)


@router.post("/weeks", response_model=WeekOut)
def create_week(data: WeekCreate, db: Session = Depends(get_db)):
    return service.create_week(db, data)


@router.delete("/weeks/{week_id}")
def delete_week(week_id: int, db: Session = Depends(get_db)):
    return service.remove_week(db, week_id)


@router.get("/days", response_model=list[DayOut])
def list_days(db: Session = Depends(get_db)):
    return service.list_days(db)


@router.post("/days", response_model=DayOut)
def create_day(data: DayCreate, db: Session = Depends(get_db)):
    return service.create_day(db, data)


@router.delete("/days/{day_id}")
def delete_day(day_id: int, db: Session = Depends(get_db)):
    return service.remove_day(db, day_id)


@router.get("/timetable", response_model=list[TimeTableOut])
def list_timetable(db: Session = Depends(get_db)):
    return service.list_timetable(db)


@router.post("/timetable", response_model=TimeTableOut)
def create_timetable(data: TimeTableCreate, db: Session = Depends(get_db)):
    return service.create_timetable(db, data)


@router.patch("/timetable/{item_id}", response_model=TimeTableOut)
def update_timetable(item_id: int, data: TimeTableUpdate, db: Session = Depends(get_db)):
    return service.update_timetable(db, item_id, data)


@router.delete("/timetable/{item_id}")
def delete_timetable(item_id: int, db: Session = Depends(get_db)):
    return service.remove_timetable(db, item_id)


@router.get("/attendance", response_model=list[AttendanceOut])
def list_attendance(db: Session = Depends(get_db)):
    return service.list_attendance(db)


@router.post("/attendance", response_model=AttendanceOut)
def create_attendance(data: AttendanceCreate, db: Session = Depends(get_db)):
    return service.create_attendance(db, data)


@router.patch("/attendance/{item_id}", response_model=AttendanceOut)
def update_attendance(item_id: int, data: AttendanceUpdate, db: Session = Depends(get_db)):
    return service.update_attendance(db, item_id, data)


@router.delete("/attendance/{item_id}")
def delete_attendance(item_id: int, db: Session = Depends(get_db)):
    return service.remove_attendance(db, item_id)


@router.get("/grades", response_model=list[GradeOut])
def list_grades(db: Session = Depends(get_db)):
    return service.list_grades(db)


@router.post("/grades", response_model=GradeOut)
def create_grade(data: GradeCreate, db: Session = Depends(get_db)):
    return service.create_grade(db, data)


@router.patch("/grades/{grade_id}", response_model=GradeOut)
def update_grade(grade_id: int, data: GradeUpdate, db: Session = Depends(get_db)):
    return service.update_grade(db, grade_id, data)


@router.delete("/grades/{grade_id}")
def delete_grade(grade_id: int, db: Session = Depends(get_db)):
    return service.remove_grade(db, grade_id)
