# model.py me we will be defining pydantic data model the blue print for employees data
from pydantic import BaseModel

class Employee(BaseModel):
    id: int
    name: str
    department: str
    age: int