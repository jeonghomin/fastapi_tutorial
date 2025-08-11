from fastapi import APIRouter
from pydantic import BaseModel
from src.services.xgboost import runModel
from src.services.xgboost import runModel2, params

house_router = router = APIRouter()

@router.post("/price/predict")
async def getPredictionOfHousePrice(crim: float, room: float):
    price = await runModel(crim, room)

    return price

@router.post("/price/predict2")
async def getPredictionOfHousePrice2(body: params):
    price = await runModel2(body)

    return price