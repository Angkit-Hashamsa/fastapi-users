from fastapi import FastAPI


from .database import engine
from .routers import posts, auth, users
from . import models

models.Base.metadata.create_all(bind=engine)


app = FastAPI()
app.include_router(posts.router)
app.include_router(auth.router)
app.include_router(users.router)

@app.get('/')
def initial():
    return {'hello':'world'}



