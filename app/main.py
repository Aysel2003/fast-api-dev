from fastapi import FastAPI
from . import models
from .database import engine
from .routers import user, post, auth, vote
from .config import settings
from fastapi.middleware.cors import CORSMiddleware

print(settings.database_username)

#models.Base.metadata.create_all(bind = engine) ## as now we re creating new tables with alembic no need for sqlalchemy to create for us

app = FastAPI()

##This is for making it work for different domain when sending requests
origins = ["https://www.google.com", "https://www.youtube.com"] ## we can decide which browsers can send requests
## we can also put * for making it public 

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get('/') ## decorator, it is used as an api help us to just make this function work, http method, get request, 
## and / here is the root path
async def root():
    return {'message': 'hello world'} ## shown to us as a json format on the web, the whole point is called path operation here