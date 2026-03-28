from fastapi import FastAPI
from models.db import db
from models.models import Sheep

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Sheep API running"}

@app.get("/sheep/{sheep_id}")
def get_sheep(sheep_id: int):
    return db.get_sheep(sheep_id)

@app.post("/sheep")
def add_sheep(sheep: Sheep):
    return db.add_sheep(sheep)