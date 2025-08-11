from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

# 블로그 게시물 모델
class BlogPost(BaseModel):
    id: int
    title: str
    content: str
    author: str
    created_at: datetime
    likes: int = 0

# 새 게시물 작성 요청 모델
class CreatePostRequest(BaseModel):
    title: str
    content: str
    author: str

# 게시물 수정 요청 모델
class UpdatePostRequest(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None

# 댓글 모델
class Comment(BaseModel):
    id: int
    post_id: int
    content: str
    author: str
    created_at: datetime

# 새 댓글 작성 요청 모델
class CreateCommentRequest(BaseModel):
    content: str
    author: str

blog_router = APIRouter()

# 가상의 데이터베이스 (실제로는 진짜 DB를 씁니다)
posts_db = [
    BlogPost(
        id=1,
        title="FastAPI 배우기",
        content="FastAPI는 정말 빠르고 쉬워요!",
        author="김개발",
        created_at=datetime.now(),
        likes=5
    ),
    BlogPost(
        id=2,
        title="Python 웹개발",
        content="Python으로 웹개발하는 방법을 알아봅시다.",
        author="박코딩",
        created_at=datetime.now(),
        likes=3
    )
]

comments_db = []

# 1. GET - 모든 게시물 목록 보기
@blog_router.get("/posts", response_model=List[BlogPost])
async def get_all_posts():
    """모든 게시물을 조회합니다"""
    return posts_db

# 2. GET - 특정 게시물 보기
@blog_router.get("/posts/{post_id}", response_model=BlogPost)
async def get_post(post_id: int):
    """특정 게시물을 조회합니다"""
    for post in posts_db:
        if post.id == post_id:
            return post
    raise HTTPException(status_code=404, detail="게시물을 찾을 수 없습니다")

# 3. POST - 새 게시물 작성하기
@blog_router.post("/posts", response_model=BlogPost)
async def create_post(post_data: CreatePostRequest):
    """새 게시물을 작성합니다"""
    new_post = BlogPost(
        id=len(posts_db) + 1,
        title=post_data.title,
        content=post_data.content,
        author=post_data.author,
        created_at=datetime.now(),
        likes=0
    )
    posts_db.append(new_post)
    return new_post

# 4. POST - 게시물에 좋아요 누르기
@blog_router.post("/posts/{post_id}/like")
async def like_post(post_id: int):
    """게시물에 좋아요를 누릅니다"""
    for post in posts_db:
        if post.id == post_id:
            post.likes += 1
            return {"message": f"게시물 {post_id}에 좋아요를 눌렀습니다", "likes": post.likes}
    raise HTTPException(status_code=404, detail="게시물을 찾을 수 없습니다")

# 5. POST - 댓글 작성하기
@blog_router.post("/posts/{post_id}/comments", response_model=Comment)
async def create_comment(post_id: int, comment_data: CreateCommentRequest):
    """게시물에 댓글을 작성합니다"""
    # 게시물이 존재하는지 확인
    post_exists = any(post.id == post_id for post in posts_db)
    if not post_exists:
        raise HTTPException(status_code=404, detail="게시물을 찾을 수 없습니다")
    
    new_comment = Comment(
        id=len(comments_db) + 1,
        post_id=post_id,
        content=comment_data.content,
        author=comment_data.author,
        created_at=datetime.now()
    )
    comments_db.append(new_comment)
    return new_comment

# 6. GET - 게시물의 댓글 보기
@blog_router.get("/posts/{post_id}/comments", response_model=List[Comment])
async def get_post_comments(post_id: int):
    """특정 게시물의 댓글을 조회합니다"""
    return [comment for comment in comments_db if comment.post_id == post_id]
