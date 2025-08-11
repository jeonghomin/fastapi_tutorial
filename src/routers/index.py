# index.py

from fastapi import APIRouter
# from fastapi.src.routers import post
from src.routers.user import user_router
from src.routers.post import post_router
# from src.routers.blog import blog_router
# from src.routers.ai import ai_router
from src.routers.house import house_router
# 나는 apirouter를 불러와서 router 변수에 저장할껀데, 아까만든 user.py에잇는
#  user_router를 불러와서 /user경로롤 이어붙일거야
index_router = router = APIRouter()

router.include_router(user_router, prefix="/user")
router.include_router(post_router, prefix="/post")
# router.include_router(blog_router, prefix="/blog")
# router.include_router(ai_router, prefix="/ai")
router.include_router(house_router, prefix="/house")