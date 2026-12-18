from sqlalchemy.orm import Session

from app.modules.users import repository, service


def get_user_by_id(db: Session, user_id: int):
    return repository.get_by_id(db, user_id)


get_current_user = service.get_current_user
