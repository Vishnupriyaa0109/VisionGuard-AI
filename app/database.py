"""
VisionGuard AI Database Module

Handles:
- SQLite database connection
- SQLAlchemy engine
- Session management
- Automatic table creation
"""

from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    DateTime,
)
from sqlalchemy.orm import declarative_base, sessionmaker
from datetime import datetime

from app.config import DATABASE_PATH

# -------------------------------------------------------------------
# Database URL
# -------------------------------------------------------------------

DATABASE_URL = f"sqlite:///{DATABASE_PATH}"

# -------------------------------------------------------------------
# SQLAlchemy Engine
# -------------------------------------------------------------------

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# -------------------------------------------------------------------
# Session Factory
# -------------------------------------------------------------------

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine,
)

# -------------------------------------------------------------------
# Base Class
# -------------------------------------------------------------------

Base = declarative_base()

# -------------------------------------------------------------------
# Violations Table
# -------------------------------------------------------------------

class Violation(Base):
    __tablename__ = "violations"

    id = Column(Integer, primary_key=True, index=True)

    timestamp = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False,
    )

    camera_id = Column(
        String,
        nullable=False,
    )

    violation_type = Column(
        String,
        nullable=False,
    )

    severity = Column(
        String,
        nullable=False,
    )

    confidence = Column(
        Float,
        nullable=False,
    )

    snapshot_path = Column(
        String,
        nullable=True,
    )


# -------------------------------------------------------------------
# Database Initialization
# -------------------------------------------------------------------

def init_database():
    """
    Create all database tables.
    """
    Base.metadata.create_all(bind=engine)


# -------------------------------------------------------------------
# Session Generator
# -------------------------------------------------------------------

def get_db():
    """
    Returns a database session.
    """

    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()