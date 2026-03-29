from fastapi import FastAPI
from backend.routers import users




app = FastAPI(title="BadTripper API")

app.include_router(users.router)



@app.get("/")
async def root():
    return {"message": "FastAPI its work"}