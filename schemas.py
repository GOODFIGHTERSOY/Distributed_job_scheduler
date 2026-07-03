from pydantic import BaseModel,EmailStr



class UserCreate(BaseModel):

    username: str

    email: EmailStr

    password: str


class UserLogin(BaseModel):

    email: EmailStr

    password: str


class Token(BaseModel):

    access_token: str

    token_type: str
    
class ProjectCreate(BaseModel):
    name: str
    description: str


class ProjectUpdate(BaseModel):
    name: str
    description: str


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str

    class Config:
        from_attributes = True
# -------------------------------
# Project Schemas
# -------------------------------

class ProjectCreate(BaseModel):
    name: str
    description: str


class ProjectUpdate(BaseModel):
    name: str
    description: str


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str
    organization_id: int

    class Config:
        from_attributes = True
# -------------------------------
# Queue Schemas
# -------------------------------

class QueueCreate(BaseModel):
    name: str
    priority: int = 1
    max_concurrency: int = 2


class QueueUpdate(BaseModel):
    priority: int
    max_concurrency: int
    is_paused: bool


class QueueResponse(BaseModel):
    id: int
    name: str
    priority: int
    max_concurrency: int
    is_paused: bool

    class Config:
        from_attributes = True
class JobCreate(BaseModel):
    name: str
    queue_id: int
    payload: str