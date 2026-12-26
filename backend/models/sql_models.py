"""
models/sql_models.py
--------------------
SQLAlchemy ORM models.
"""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from database.connection import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="viewer")  # 'admin' or 'viewer'
    created_at = Column(DateTime, default=datetime.utcnow)

    datasets = relationship("DatasetMetadata", back_populates="owner")


class DatasetMetadata(Base):
    __tablename__ = "datasets"

    id = Column(String, primary_key=True, index=True)  # UUID string
    filename = Column(String, nullable=False)
    rows = Column(Integer, default=0)
    columns = Column(Integer, default=0)
    uploaded_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    owner_id = Column(Integer, ForeignKey("users.id"), index=True)
    owner = relationship("User", back_populates="datasets")
