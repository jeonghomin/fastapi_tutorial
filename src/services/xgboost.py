from typing import List
import xgboost as xgb
import pandas as pd
from pydantic import BaseModel
loaded_model = xgb.XGBRegressor()

loaded_model.load_model("models/xgb_model.json")

async def runModel(crim: float, room: float) -> List[float]:
    # 받은 파라미터를 실제로 사용
    dic = {
        "CRIM": [crim],        # ← 실제 받은 crim 값 사용
        "ZN": [room],          # ← 실제 받은 room 값 사용
        "INDUS": [22.37],      # 나머지는 기본값
        "CHAS": [0],
        "NOX": [0.145],
        "RM": [4.533],
        "AGE": [66.7],
        "DIS": [4.291],
        "RAD": [13],
        "TAX": [333.333],
        "PTRATIO": [21.0],
        "B": [197.6],
        "LSTAT": [23.4],
    }   

    input = pd.DataFrame.from_dict(dic, orient='columns')

    z = loaded_model.predict(input)

    result: List[float] = z.tolist()

    return result

class params(BaseModel):
    crim: float
    zn: float
    indus: float
    chas: int
    nox: float
    room: float
    age: float
    dis: float
    rad: int
    tax: float
    ptratio: float
    b: float
    lstat: float

async def runModel2(body: params) -> List[float]:
    # 받은 파라미터를 실제로 사용
    dic = {
    "CRIM": [body.crim],
    "ZN": [body.zn],
    "INDUS": [body.indus],
    "CHAS": [body.chas],
    "NOX": [body.nox],
    "RM": [body.room],
    "AGE": [body.age],
    "DIS": [body.dis],
    "RAD": [body.rad],
    "TAX": [body.tax],
    "PTRATIO": [body.ptratio],
    "B": [body.b],
    "LSTAT": [body.lstat],
  }
    
 

    input = pd.DataFrame.from_dict(dic, orient='columns')

    z = loaded_model.predict(input)

    result: List[float] = z.tolist()

    return result