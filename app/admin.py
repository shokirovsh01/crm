"""Create a local administrator without exposing a public bootstrap endpoint."""
from getpass import getpass

from app.main import Base, engine
from app.modules.users import repository
from app.modules.users.models import Role, UserRole
from app.modules.users.schemas import RegisterData
from app.modules.users.service import register_user
from app.shared.database import SessionLocal


def main():
    Base.metadata.create_all(engine)
    phone = input("Телефон нового администратора: ").strip()
    password = getpass("Пароль (минимум 8 символов): ")
    if password != getpass("Повторите пароль: "):
        raise SystemExit("Пароли не совпадают")
    with SessionLocal() as db:
        if repository.get_by_phone(db, phone):
            raise SystemExit("Номер уже занят. Используйте новый номер.")
        user = register_user(db, RegisterData(phone_number=phone, password=password))
        role = repository.get_role_by_name(db, "admin") or Role(name="admin")
        db.add(UserRole(user_obj=user, role_obj=role))
        db.commit()


if __name__ == "__main__":
    main()
