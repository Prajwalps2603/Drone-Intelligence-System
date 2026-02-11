import pandas as pd
from fastapi import APIRouter

router = APIRouter()

@router.get("/drones")
def get_drones():
    df = pd.read_csv("data/processed/drones.csv")
    return df.to_dict(orient="records")
