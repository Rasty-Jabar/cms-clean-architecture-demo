from sqlalchemy.orm import Session
from ..domain.user_entity import User
from ..domain.repositories import UserRepository
from .models import UserModel


class UserRepositorySQL(UserRepository):
    """
    Simple repository for User entity.
    Identity service is external in the real system,
    but the PoC will use this to simulate roles.
    """

    def __init__(self, db: Session):
        self.db = db

    def get_user_by_id(self, user_id: int):
        record = self.db.query(UserModel).filter(UserModel.id == user_id).first()
        if not record:
            return None

        return User(
            id=record.id,
            tenant_id=record.tenant_id,
            role=record.role
        )
