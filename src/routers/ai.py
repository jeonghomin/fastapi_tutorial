import asyncio
import random
from typing import List, Dict, Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import time

# AI 모델 입력 데이터 모델
class ModelInput(BaseModel):
    text: str
    model_type: str = "gpt-3.5"
    temperature: float = 0.7

# AI 모델 응답 모델
class ModelResponse(BaseModel):
    predictions: List[float]
    confidence: float
    processing_time: float
    model_used: str

ai_router = APIRouter()

# 가상의 AI 모델 실행 함수
async def runModel(input_data: str, model_type: str = "gpt-3.5") -> List[float]:
    """
    AI 모델을 실행하여 예측 결과를 반환합니다.
    
    Args:
        input_data: 입력 텍스트
        model_type: 사용할 모델 타입
        
    Returns:
        List[float]: 예측 결과 (확률값들의 리스트)
    """
    # 실제로는 여기서 진짜 AI 모델을 실행합니다
    # 지금은 시뮬레이션을 위해 잠시 기다립니다
    await asyncio.sleep(2)  # 2초 대기 (AI 모델 실행 시뮬레이션)
    
    # 가상의 예측 결과 생성
    if model_type == "gpt-3.5":
        # 감정 분석: [긍정, 부정, 중립] 확률
        predictions = [random.uniform(0.1, 0.9) for _ in range(3)]
        # 확률 합계를 1.0으로 정규화
        total = sum(predictions)
        predictions = [p/total for p in predictions]
    else:
        # 다른 모델 타입
        predictions = [random.uniform(0.0, 1.0) for _ in range(5)]
    
    return predictions

# AI 모델 실행 API 엔드포인트
@ai_router.post("/predict", response_model=ModelResponse)
async def predict_with_ai(input_data: ModelInput):
    """
    AI 모델을 사용하여 예측을 수행합니다.
    """
    start_time = time.time()
    
    try:
        # AI 모델 실행 (비동기로 처리)
        predictions = await runModel(input_data.text, input_data.model_type)
        
        processing_time = time.time() - start_time
        
        # 결과 반환
        return ModelResponse(
            predictions=predictions,
            confidence=random.uniform(0.7, 0.99),  # 신뢰도
            processing_time=processing_time,
            model_used=input_data.model_type
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"AI 모델 실행 중 오류: {str(e)}")

# 여러 모델을 동시에 실행하는 함수
async def runMultipleModels(input_data: str) -> Dict[str, List[float]]:
    """
    여러 AI 모델을 동시에 실행하여 결과를 비교합니다.
    """
    # 여러 모델을 동시에 실행 (비동기의 진짜 장점!)
    tasks = [
        runModel(input_data, "gpt-3.5"),
        runModel(input_data, "gpt-4"),
        runModel(input_data, "bert")
    ]
    
    # 모든 모델이 완료될 때까지 기다림 (동시 실행)
    results = await asyncio.gather(*tasks)
    
    return {
        "gpt-3.5": results[0],
        "gpt-4": results[1], 
        "bert": results[2]
    }

# 모델 비교 API
@ai_router.post("/compare-models")
async def compare_models(input_data: ModelInput):
    """
    여러 AI 모델의 결과를 비교합니다.
    """
    results = await runMultipleModels(input_data.text)
    return {
        "input": input_data.text,
        "comparison": results,
        "message": "여러 모델의 결과를 비교했습니다."
    }

# asyncio.gather 이해를 위한 간단한 예시
async def simple_example():
    """
    asyncio.gather의 기본 개념을 보여주는 간단한 예시
    """
    
    # 1. 순차 실행 (느림)
    print("=== 순차 실행 (느림) ===")
    start_time = time.time()
    
    result1 = await asyncio.sleep(1)  # 1초 대기
    result2 = await asyncio.sleep(1)  # 1초 대기
    result3 = await asyncio.sleep(1)  # 1초 대기
    
    sequential_time = time.time() - start_time
    print(f"순차 실행 시간: {sequential_time:.2f}초")
    
    # 2. 동시 실행 (빠름)
    print("\n=== 동시 실행 (빠름) ===")
    start_time = time.time()
    
    # 3개의 작업을 동시에 시작
    tasks = [
        asyncio.sleep(1),  # 1초 대기
        asyncio.sleep(1),  # 1초 대기
        asyncio.sleep(1)   # 1초 대기
    ]
    
    # 모든 작업이 완료될 때까지 기다림
    results = await asyncio.gather(*tasks)
    
    parallel_time = time.time() - start_time
    print(f"동시 실행 시간: {parallel_time:.2f}초")
    
    return {
        "순차_실행_시간": sequential_time,
        "동시_실행_시간": parallel_time,
        "시간_절약": sequential_time - parallel_time
    }

# 간단한 예시를 테스트할 수 있는 API
@ai_router.get("/test-gather")
async def test_gather():
    """
    asyncio.gather의 동작을 테스트합니다
    """
    return await simple_example()

# 더 복잡한 예시: 여러 API 호출을 동시에
async def fetch_multiple_apis():
    """
    여러 외부 API를 동시에 호출하는 예시
    """
    import aiohttp  # 실제로는 이 라이브러리를 사용합니다
    
    # 가상의 API 호출 함수들
    async def call_weather_api():
        await asyncio.sleep(1)  # 날씨 API 호출 시뮬레이션
        return {"weather": "맑음", "temperature": 25}
    
    async def call_news_api():
        await asyncio.sleep(1.5)  # 뉴스 API 호출 시뮬레이션
        return {"news": "오늘의 주요 뉴스", "category": "IT"}
    
    async def call_stock_api():
        await asyncio.sleep(0.8)  # 주식 API 호출 시뮬레이션
        return {"stock": "삼성전자", "price": 75000}
    
    # 3개의 API를 동시에 호출
    tasks = [
        call_weather_api(),
        call_news_api(),
        call_stock_api()
    ]
    
    # 모든 API 응답을 기다림 (가장 오래 걸리는 API만큼만 시간 소요)
    weather, news, stock = await asyncio.gather(*tasks)
    
    return {
        "weather_data": weather,
        "news_data": news,
        "stock_data": stock,
        "message": "모든 API를 동시에 호출했습니다!"
    }

# API 동시 호출 테스트
@ai_router.get("/test-multiple-apis")
async def test_multiple_apis():
    """
    여러 API를 동시에 호출하는 예시를 테스트합니다
    """
    return await fetch_multiple_apis()
