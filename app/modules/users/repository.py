from sqlalchemy.orm import Session

from app.modules.users.models import Profile, Role, User, UserRole
from app.modules.users.schemas import ProfileCreate, ProfileUpdate


def get_by_phone(db: Session, phone_number: str):
    return db.query(User).filter(User.phone_number == phone_number).first()


def get_by_id(db: Session, user_id: int):
    return db.get(User, user_id)


def get_all_users(db: Session):
    return db.query(User).all()


def create_user(db: Session, phone_number: str, password_hash: str):
    user = User(phone_number=phone_number, password=password_hash)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user: User):
    db.delete(user)
    db.commit()


def get_all_roles(db: Session):
    return db.query(Role).all()


def get_role_by_id(db: Session, role_id: int):
    return db.get(Role, role_id)


def get_role_by_name(db: Session, name: str):
    return db.query(Role).filter(Role.name == name).first()


def create_role(db: Session, name: str):
    role = Role(name=name)
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


def delete_role(db: Session, role: Role):
    db.delete(role)
    db.commit()


def get_user_roles(db: Session, user_id: int):
    return db.query(UserRole).filter(UserRole.user == user_id).all()


def create_user_role(db: Session, user_id: int, role_id: int):
    item = UserRole(user=user_id, role=role_id)
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


def get_all_profiles(db: Session):
    return db.query(Profile).all()


def get_profile_by_id(db: Session, profile_id: int):
    return db.get(Profile, profile_id)


def get_profile_by_user(db: Session, user_id: int):
    return db.query(Profile).filter(Profile.user_id == user_id).first()


def create_profile(db: Session, data: ProfileCreate):
    profile = Profile(
        user_id=data.user_id,
        first_name=data.first_name,
        last_name=data.last_name,
        status=data.status,
        avatar=data.avatar,
        birth_date=data.birth_date,
        adress=data.adress,
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    return profile


def update_profile(db: Session, profile: Profile, data: ProfileUpdate):
    if data.first_name is not None:
        profile.first_name = data.first_name
    if data.last_name is not None:
        profile.last_name = data.last_name
    if data.status is not None:
        profile.status = data.status
    if data.avatar is not None:
        profile.avatar = data.avatar
    if data.birth_date is not None:
        profile.birth_date = data.birth_date
    if data.adress is not None:
        profile.adress = data.adress
    db.commit()
    db.refresh(profile)
    return profile


def delete_profile(db: Session, profile: Profile):
    db.delete(profile)
    db.commit()
