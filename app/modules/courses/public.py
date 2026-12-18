from sqlalchemy.orm import Session

from app.modules.courses import repository


def get_group_by_id(db: Session, group_id: int):
    return repository.get_group_by_id(db, group_id)
