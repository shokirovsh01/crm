from sqlalchemy.orm import Session

from app.modules.courses.models import Course, Group, MentorEnrollment, StudentEnrollment
from app.modules.courses.schemas import (
    CourseCreate,
    CourseUpdate,
    GroupCreate,
    GroupUpdate,
    MentorEnrollmentCreate,
    StudentEnrollmentCreate,
)


def get_all_courses(db: Session):
    return db.query(Course).all()


def get_course_by_id(db: Session, course_id: int):
    return db.get(Course, course_id)


def create_course(db: Session, data: CourseCreate):
    course = Course(name=data.name, price=data.price)
    db.add(course)
    db.commit()
    db.refresh(course)
    return course


def update_course(db: Session, course: Course, data: CourseUpdate):
    if data.name is not None:
        course.name = data.name
    if data.price is not None:
        course.price = data.price
    db.commit()
    db.refresh(course)
    return course


def delete_course(db: Session, course: Course):
    db.delete(course)
    db.commit()


def get_all_groups(db: Session):
    return db.query(Group).all()


def get_group_by_id(db: Session, group_id: int):
    return db.get(Group, group_id)


def create_group(db: Session, data: GroupCreate):
    group = Group(
        title=data.title,
        course_id=data.course_id,
        description=data.description,
        status=data.status,
        start_date=data.start_date,
        end_date=data.end_date,
        classroom=data.classroom,
    )
    db.add(group)
    db.commit()
    db.refresh(group)
    return group


def update_group(db: Session, group: Group, data: GroupUpdate):
    if data.title is not None:
        group.title = data.title
    if data.course_id is not None:
        group.course_id = data.course_id
    if data.description is not None:
        group.description = data.description
    if data.status is not None:
        group.status = data.status
    if data.start_date is not None:
        group.start_date = data.start_date
    if data.end_date is not None:
        group.end_date = data.end_date
    if data.classroom is not None:
        group.classroom = data.classroom
    db.commit()
    db.refresh(group)
    return group


def delete_group(db: Session, group: Group):
    db.delete(group)
    db.commit()


def get_all_mentor_enrollments(db: Session):
    return db.query(MentorEnrollment).all()


def get_mentor_enrollment_by_id(db: Session, item_id: int):
    return db.get(MentorEnrollment, item_id)


def create_mentor_enrollment(db: Session, data: MentorEnrollmentCreate):
    item = MentorEnrollment(mentor_id=data.mentor_id, group_id=data.group_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def delete_mentor_enrollment(db: Session, item: MentorEnrollment):
    db.delete(item)
    db.commit()


def get_all_student_enrollments(db: Session):
    return db.query(StudentEnrollment).all()


def get_student_enrollment_by_id(db: Session, item_id: int):
    return db.get(StudentEnrollment, item_id)


def create_student_enrollment(db: Session, data: StudentEnrollmentCreate):
    item = StudentEnrollment(student_id=data.student_id, group_id=data.group_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def delete_student_enrollment(db: Session, item: StudentEnrollment):
    db.delete(item)
    db.commit()
