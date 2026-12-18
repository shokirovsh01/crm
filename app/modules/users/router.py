from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.modules.users import service
from app.modules.users.models import User
from app.modules.users.schemas import (
    LoginData,
    ProfileCreate,
    ProfileOut,
    ProfileUpdate,
    RefreshData,
    RegisterData,
    RoleCreate,
    RoleOut,
    Tokens,
    UserOut,
    UserRoleCreate,
    UserRoleOut,
)
from app.shared.database import get_db

router = APIRouter(tags=["Users & Auth"])


@router.post("/auth/register", response_model=UserOut, dependencies=[Depends(service.require_admin)])
def register(data: RegisterData, db: Session = Depends(get_db)):
    return service.register_user(db, data)


@router.post("/auth/login", response_model=Tokens)
def login(data: LoginData, db: Session = Depends(get_db)):
    return service.login_user(db, data)


@router.post("/auth/refresh", response_model=Tokens)
def refresh(data: RefreshData, db: Session = Depends(get_db)):
    return service.refresh_tokens(db, data)


@router.get("/auth/me", response_model=UserOut)
def me(user: User = Depends(service.get_current_user)):
    return user


admin_router = APIRouter(dependencies=[Depends(service.require_admin)])


@admin_router.get("/users", response_model=list[UserOut])
def list_users(db: Session = Depends(get_db)):
    return service.list_users(db)


@admin_router.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return service.get_user(db, user_id)


@admin_router.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), admin=Depends(service.require_admin)):
    if admin.id == user_id:
        raise HTTPException(409, "Нельзя удалить собственный аккаунт")
    return service.remove_user(db, user_id)


@admin_router.get("/roles", response_model=list[RoleOut])
def list_roles(db: Session = Depends(get_db)):
    return service.list_roles(db)


@admin_router.post("/roles", response_model=RoleOut)
def create_role(data: RoleCreate, db: Session = Depends(get_db)):
    return service.create_role(db, data)


@admin_router.delete("/roles/{role_id}")
def delete_role(role_id: int, db: Session = Depends(get_db)):
    return service.remove_role(db, role_id)


@admin_router.post("/user-roles", response_model=UserRoleOut)
def assign_role(data: UserRoleCreate, db: Session = Depends(get_db)):
    return service.assign_role(db, data)


@admin_router.get("/users/{user_id}/roles", response_model=list[UserRoleOut])
def list_user_roles(user_id: int, db: Session = Depends(get_db)):
    return service.list_user_roles(db, user_id)


@admin_router.get("/profiles", response_model=list[ProfileOut])
def list_profiles(db: Session = Depends(get_db)):
    return service.list_profiles(db)


@admin_router.post("/profiles", response_model=ProfileOut)
def create_profile(data: ProfileCreate, db: Session = Depends(get_db)):
    return service.create_profile(db, data)


@admin_router.get("/profiles/{profile_id}", response_model=ProfileOut)
def get_profile(profile_id: int, db: Session = Depends(get_db)):
    return service.get_profile(db, profile_id)


@admin_router.patch("/profiles/{profile_id}", response_model=ProfileOut)
def update_profile(profile_id: int, data: ProfileUpdate, db: Session = Depends(get_db)):
    return service.update_profile(db, profile_id, data)


@admin_router.delete("/profiles/{profile_id}")
def delete_profile(profile_id: int, db: Session = Depends(get_db)):
    return service.remove_profile(db, profile_id)


router.include_router(admin_router)
