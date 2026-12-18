from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.modules.courses import service
from app.modules.courses.schemas import (
    CourseCreate,
    CourseOut,
    CourseUpdate,
    GroupCreate,
    GroupOut,
    GroupUpdate,
    MentorEnrollmentCreate,
    MentorEnrollmentOut,
    StudentEnrollmentCreate,
    StudentEnrollmentOut,
)
from app.shared.database import get_db

router = APIRouter(tags=["Courses & Groups"])


@router.get("/courses", response_model=list[CourseOut])
def list_courses(db: Session = Depends(get_db)):
    return service.list_courses(db)


@router.post("/courses", response_model=CourseOut)
def create_course(data: CourseCreate, db: Session = Depends(get_db)):
    return service.create_course(db, data)


@router.get("/courses/{course_id}", response_model=CourseOut)
def get_course(course_id: int, db: Session = Depends(get_db)):
    return service.get_course(db, course_id)


@router.patch("/courses/{course_id}", response_model=CourseOut)
def update_course(course_id: int, data: CourseUpdate, db: Session = Depends(get_db)):
    return service.update_course(db, course_id, data)


@router.delete("/courses/{course_id}")
def delete_course(course_id: int, db: Session = Depends(get_db)):
    return service.remove_course(db, course_id)


@router.get("/groups", response_model=list[GroupOut])
def list_groups(db: Session = Depends(get_db)):
    return service.list_groups(db)


@router.post("/groups", response_model=GroupOut)
def create_group(data: GroupCreate, db: Session = Depends(get_db)):
    return service.create_group(db, data)


@router.get("/groups/{group_id}", response_model=GroupOut)
def get_group(group_id: int, db: Session = Depends(get_db)):
    return service.get_group(db, group_id)


@router.patch("/groups/{group_id}", response_model=GroupOut)
def update_group(group_id: int, data: GroupUpdate, db: Session = Depends(get_db)):
    return service.update_group(db, group_id, data)


@router.delete("/groups/{group_id}")
def delete_group(group_id: int, db: Session = Depends(get_db)):
    return service.remove_group(db, group_id)


@router.get("/mentor-enrollments", response_model=list[MentorEnrollmentOut])
def list_mentor_enrollments(db: Session = Depends(get_db)):
    return service.list_mentor_enrollments(db)


@router.post("/mentor-enrollments", response_model=MentorEnrollmentOut)
def create_mentor_enrollment(data: MentorEnrollmentCreate, db: Session = Depends(get_db)):
    return service.create_mentor_enrollment(db, data)


@router.delete("/mentor-enrollments/{item_id}")
def delete_mentor_enrollment(item_id: int, db: Session = Depends(get_db)):
    return service.remove_mentor_enrollment(db, item_id)


@router.get("/student-enrollments", response_model=list[StudentEnrollmentOut])
def list_student_enrollments(db: Session = Depends(get_db)):
    return service.list_student_enrollments(db)


@router.post("/student-enrollments", response_model=StudentEnrollmentOut)
def create_student_enrollment(data: StudentEnrollmentCreate, db: Session = Depends(get_db)):
    return service.create_student_enrollment(db, data)


@router.delete("/student-enrollments/{item_id}")
def delete_student_enrollment(item_id: int, db: Session = Depends(get_db)):
    return service.remove_student_enrollment(db, item_id)
