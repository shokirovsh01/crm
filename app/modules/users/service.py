from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from app.modules.users import repository
from app.modules.users.schemas import (
    LoginData,
    ProfileCreate,
    ProfileUpdate,
    RefreshData,
    RegisterData,
    RoleCreate,
    Tokens,
    UserRoleCreate,
)
from app.shared.database import get_db
from app.shared.security import (
    check_password,
    hash_password,
    make_access_token,
    make_refresh_token,
    read_token,
)

bearer = HTTPBearer()


def make_tokens(user_id: int):
    return Tokens(
        access_token=make_access_token(user_id),
        refresh_token=make_refresh_token(user_id),
    )


def register_user(db: Session, data: RegisterData):
    old_user = repository.get_by_phone(db, data.phone_number)
    if old_user:
        raise HTTPException(status_code=400, detail="Этот номер уже занят")

    return repository.create_user(db, data.phone_number, hash_password(data.password))


def login_user(db: Session, data: LoginData):
    user = repository.get_by_phone(db, data.phone_number)
    if not user or not check_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Неверный номер или пароль")

    return make_tokens(user.id)


def refresh_tokens(db: Session, data: RefreshData):
    user_id = read_token(data.refresh_token, "refresh")
    if not user_id:
        raise HTTPException(status_code=401, detail="Неверный refresh токен")

    user = repository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="Пользователь не найден")

    return make_tokens(user.id)


def get_current_user(
    creds: HTTPAuthorizationCredentials = Depends(bearer),
    db: Session = Depends(get_db),
):
    user_id = read_token(creds.credentials, "access")
    if not user_id:
        raise HTTPException(status_code=401, detail="Неверный или просроченный токен")

    user = repository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=401, detail="Пользователь не найден")

    return user


def require_admin(user=Depends(get_current_user)):
    if not any(link.role_obj.name == "admin" for link in user.user_roles):
        raise HTTPException(403, "Для доступа к CRM нужна роль admin")
    return user


def list_users(db: Session):
    return repository.get_all_users(db)


def get_user(db: Session, user_id: int):
    user = repository.get_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="Пользователь не найден")
    return user


def remove_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    repository.delete_user(db, user)
    return {"deleted": True}


def list_roles(db: Session):
    return repository.get_all_roles(db)


def create_role(db: Session, data: RoleCreate):
    if repository.get_role_by_name(db, data.name):
        raise HTTPException(status_code=400, detail="Такая роль уже есть")
    return repository.create_role(db, data.name)


def remove_role(db: Session, role_id: int):
    role = repository.get_role_by_id(db, role_id)
    if not role:
        raise HTTPException(status_code=404, detail="Роль не найдена")
    if role.name == "admin":
        raise HTTPException(409, "Системную роль нельзя удалить")
    repository.delete_role(db, role)
    return {"deleted": True}


def assign_role(db: Session, data: UserRoleCreate):
    get_user(db, data.user)
    if not repository.get_role_by_id(db, data.role):
        raise HTTPException(status_code=404, detail="Роль не найдена")
    if any(link.role == data.role for link in repository.get_user_roles(db, data.user)):
        raise HTTPException(409, "Роль уже назначена")
    return repository.create_user_role(db, data.user, data.role)


def list_user_roles(db: Session, user_id: int):
    get_user(db, user_id)
    return repository.get_user_roles(db, user_id)


def list_profiles(db: Session):
    return repository.get_all_profiles(db)


def get_profile(db: Session, profile_id: int):
    profile = repository.get_profile_by_id(db, profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Профиль не найден")
    return profile


def create_profile(db: Session, data: ProfileCreate):
    get_user(db, data.user_id)
    if repository.get_profile_by_user(db, data.user_id):
        raise HTTPException(status_code=400, detail="У пользователя уже есть профиль")
    return repository.create_profile(db, data)


def update_profile(db: Session, profile_id: int, data: ProfileUpdate):
    profile = get_profile(db, profile_id)
    return repository.update_profile(db, profile, data)


def remove_profile(db: Session, profile_id: int):
    profile = get_profile(db, profile_id)
    repository.delete_profile(db, profile)
    return {"deleted": True}
