import sys
import tempfile
import os
from pathlib import Path

# Add project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# CRITICAL: Import models FIRST to register them with Base.metadata
# before importing app (which might try to use Base)
from app.infrastructure.db import Base, get_db
from app.infrastructure.models import ComplaintModel, AuditLogModel, UserModel

from app.main import app


# ---------- Create a test database (temporary file-based SQLite) ----------
# Use a temporary file instead of in-memory to avoid connection issues
TEST_DB_FILE = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
TEST_DB_FILE.close()
TEST_DATABASE_URL = f"sqlite:///{TEST_DB_FILE.name}"

engine = create_engine(
    TEST_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine
)


# ---------- Override FastAPI dependency ----------
def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


# ---------- Pytest Fixture for Database Session ----------
@pytest.fixture(scope="function")
def db_session():
    """Provides a database session for test setup/teardown"""
    # Create all tables first
    Base.metadata.create_all(bind=engine)
    
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---------- Pytest Fixture for Client ----------
@pytest.fixture(scope="function")
def client(db_session):
    # Tables are already created by db_session fixture
    # Ensure all models are registered
    assert ComplaintModel is not None
    assert AuditLogModel is not None
    assert UserModel is not None
    
    yield TestClient(app)
    
    # Clean up
    Base.metadata.drop_all(bind=engine)


# Clean up test database file after all tests
@pytest.fixture(scope="session", autouse=True)
def cleanup_test_db():
    yield
    # Remove test database file after all tests complete
    if os.path.exists(TEST_DB_FILE.name):
        os.unlink(TEST_DB_FILE.name)
