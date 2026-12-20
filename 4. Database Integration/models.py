# This code is used to create an Employee table in a database using SQLAlchemy ORM.
from sqlalchemy import Column, Integer, String
from database import Base


class Employee(Base):
    __tablename__ = 'employees'
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)