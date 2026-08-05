from fastapi import FastAPI
from app.core.database import engine
from sqlalchemy import text

app = FastAPI(title="AI Interview Coach", version="1.0.0")

@app.get("/")
async def health_check():
    return {"status": "running", "message": "AI Interview Coach API"}

# @app.get("/db-check")
# async def db_check():
#     async with engine.connect() as conn:
#         await conn.execute(text("SELECT 1"))
#     return {"database": "connected"}