from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class RegisterData(BaseModel):
    phone_number: str = Field(min_length=4, max_length=20, pattern=r"^\+?[0-9][0-9 ()-]*$")
    password: str = Field(min_length=8, max_length=256)


class LoginData(BaseModel):
    phone_number: str
    password: str


class RefreshData(BaseModel):
    refresh_token: str


class Tokens(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    phone_number: str

    model_config = ConfigDict(from_attributes=True)


class RoleCreate(BaseModel):
    name: str


class RoleOut(BaseModel):
    id: int
    name: str

    model_config = ConfigDict(from_attributes=True)


class UserRoleCreate(BaseModel):
    user: int
    role: int


class UserRoleOut(BaseModel):
    id: int
    user: int
    role: int

    model_config = ConfigDict(from_attributes=True)


class ProfileCreate(BaseModel):
    user_id: int
    first_name: str
    last_name: str
    status: str | None = None
    avatar: str | None = None
    birth_date: date | None = None
    adress: str | None = None


class ProfileUpdate(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    status: str | None = None
    avatar: str | None = None
    birth_date: date | None = None
    adress: str | None = None


class ProfileOut(BaseModel):
    id: int
    user_id: int
    first_name: str
    last_name: str
    status: str | None = None
    avatar: str | None = None
    birth_date: date | None = None
    adress: str | None = None

    model_config = ConfigDict(from_attributes=True)
