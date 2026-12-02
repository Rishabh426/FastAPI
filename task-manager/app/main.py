from fastapi import FastAPI
from sqlalchemy import text

from app.database import engine

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "Task manager API is running",
    }

@app.get("/dbcheck")
def db_check():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        value = result.scalar()
    
    return {
        "database_connected": True,
        "result": value,
    }