from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional
from pydantic.types import conint

class PostBase(BaseModel): ##this is the schema(pydantic) of the post, check the
    ## validation, if i delete smth from body in postman, it throws an error
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime


class Post(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserOut ## so here as well we add owner to the schema response
    ## and we put Userout here, and change the position of userout to avoid error 
    ## so in this case it should return the pydantic model
    class Config:
        orm_mode = True

class PostOut(BaseModel):  ## this is for response model schema for joining posts
    Post: Post
    votes: int

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    

class UserLogin(BaseModel): # this is for creating a schema for users in order to login appropriately
    email: EmailStr
    password: str
    ## after oauth2passwordresponseform no need for this schema

class Token(BaseModel): ## this is for token in order to receive data properly
    access_token: str
    token_type: str 

class TokenData(BaseModel): # this one is for payload data
    id: Optional[str]

class Vote(BaseModel):
    post_id: int
    dir: conint(ge = 0, le=1) ## demeli bu vote table ucun schemadir, hem post id hem direction daxil
    ## etmeliyik body hissesine. dir ise 1 demekdir ki 0 olsa onda postu beyenirik
    ## 0 olsa ise beyenmirik, yeni ele sistem ola biler ki postu beyenim sonra geri cekim
    ## conint ise o demekdir ki bu ancaq 0 ve 1 ola biler ge ve le greater less menasini verir


