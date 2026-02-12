from fastapi import FastAPI
from app.routes import users, todos
from app import auth
from app.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(users.router)
app.include_router(auth.router)
app.include_router(todos.router)

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI!"}
