from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from .db import Base


class ComplaintModel(Base):
    __tablename__ = "complaints"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, index=True)
    user_id = Column(Integer, index=True)
    category = Column(String(100))
    description = Column(Text)
    attachment_url = Column(String(255), nullable=True)
    status = Column(String(30), default="NEW")
    created_at = Column(DateTime, default=datetime.utcnow)


class AuditLogModel(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    tenant_id = Column(Integer, index=True)
    complaint_id = Column(Integer, index=True)
    user_id = Column(Integer)
    action = Column(String(255))
    timestamp = Column(DateTime, default=datetime.utcnow)


class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    tenant_id = Column(Integer)
    role = Column(String(50))   # e.g., "CONSUMER", "STAFF"
    email = Column(String(120))
