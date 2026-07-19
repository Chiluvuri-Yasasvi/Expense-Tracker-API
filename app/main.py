from fastapi import FastAPI
from app.database import engine, Base
import app.models
from app.routers import users
from app.routers import expenses


Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(expenses.router)
app.include_router(users.router)

@app.get("/")
def home():
    return {"message": "Welcome to Expense Tracker API"}