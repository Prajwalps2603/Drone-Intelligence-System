import pandas as pd
from fastapi import APIRouter

router = APIRouter()

@router.get("/regulations")
def get_regulations():
    df = pd.read_csv("data/processed/regulations.csv")
    return df.to_dict(orient="records")
