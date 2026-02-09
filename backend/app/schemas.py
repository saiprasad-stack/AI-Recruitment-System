from pydantic import BaseModel

class UserCreate(BaseModel):
    email: str
    password: str
    role: str

class JobCreate(BaseModel):
    title: str
    skills: str
