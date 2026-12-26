from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, EmailStr

class UserBase(BaseModel):
    username: str = Field(min_length=1, max_length=50)
    email: EmailStr = Field(max_length=120)

class UserCreate(UserBase):
    password:str = Field(min_length=8)


class UserPublicResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True) # setting that lets a model read data from object attributes (obj.attr) instead of only dictionaries (obj["attr"])

    id: int
    username: str
    image_file: str | None
    image_path: str

class UserPrivateResponse(UserPublicResponse):
    email: EmailStr


class UserUpdate(UserBase):
    username: str | None = Field(default=None, min_length=1, max_length=50)
    email: EmailStr | None = Field(default=None, max_length=120)

class Token(BaseModel):
    access_token: str
    token_type: str


class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100) 
    content: str  = Field(min_length=1)


class PostCreate(PostBase):
    pass


class PostUpdate(PostBase):
    title: str | None = Field(default=None, min_length=1, max_length=100) 
    content: str | None = Field(default=None, min_length=1)


class PostResponse(PostBase):
    model_config = ConfigDict(from_attributes=True) # setting that lets a model read data from object attributes (obj.attr) instead of only dictionaries (obj["attr"])

    id: int
    user_id:int
    date_posted: datetime
    author: UserPublicResponse

class PaginatedPostsResponse(BaseModel):
    posts: list[PostResponse]
    total: int
    skip: int
    limit: int
    has_more: bool


class ForgotPasswordRequest(BaseModel):
    email: EmailStr = Field(max_length=120)


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str = Field(min_length=8)


class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str = Field(min_length=8)