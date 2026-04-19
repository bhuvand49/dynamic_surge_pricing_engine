# US-017 implementation
from fastapi import FastAPI
from storage.db_client import DBClient
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all (for development)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

db = DBClient()


@app.get("/")
def home():
    return {"message": "Dynamic Surge Pricing API Running"}


# 🔹 Get all records
@app.get("/surge/all")
def get_all_surge():
    data = db.get_all_records()
    return {"data": data}


# 🔹 Get by zone
@app.get("/surge/zone/{zone}")
def get_by_zone(zone: str):
    data = db.get_records_by_zone(zone)
    return {"data": data}


# 🔹 Get recent records
@app.get("/surge/recent")
def get_recent():
    data = db.get_recent_records()
    return {"data": data}

from pydantic import BaseModel

# Request body model
class SurgeData(BaseModel):
    zone: str
    demand: int
    supply: int
    surge_multiplier: float


# 🔹 POST endpoint (US-017)
@app.post("/surge/add")
def add_surge(data: SurgeData):
    db.insert_record(
        data.zone,
        data.demand,
        data.supply,
        data.surge_multiplier
    )
    return {"message": "Surge data inserted successfully"}