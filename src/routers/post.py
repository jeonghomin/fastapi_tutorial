from re import L
from fastapi import APIRouter
from typing import Optional
from pydantic import BaseModel

# Pydantic 모델 정의 - 데이터 검증을 위한 스키마
class PostQuery(BaseModel):
    content: Optional[str] = None
    isArticle: bool = False

class PostResponse(BaseModel):
    message: str
    content: Optional[str]
    isArticle: bool
    number: int

post_router = router = APIRouter()

@router.get("/{number}", response_model=PostResponse)
async def getpost(number: int, content: Optional[str] = None, isArticle: bool = False):
    # Pydantic 모델로 응답 데이터 검증
    return PostResponse(
        message=f"{number}번째 포스트입니다.",
        content=content,
        isArticle=isArticle,
        number=number
    )




