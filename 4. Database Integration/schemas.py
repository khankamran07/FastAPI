# This code defines Pydantic models (schemas) in FastAPI. 
# These schemas are used for data validation,accepting input from users, updating employee details, 
# and returning employee data in a structured format.

from pydantic import BaseModel, EmailStr
# from typing import Optional


class EmployeeBase(BaseModel):
    name: str
    email: EmailStr


class EmployeeCreate(EmployeeBase):
    pass


class EmployeeUpdate(EmployeeBase):
    pass


class EmployeeOut(EmployeeBase):
    id: int


    class Config:
        orm_mode = True