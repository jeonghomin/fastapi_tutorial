# # FastAPI 라이브러리를 가져옵니다
# from fastapi import FastAPI
# # uvicorn은 ASGI 서버로, FastAPI 애플리케이션을 실행하는데 사용됩니다
# import uvicorn

# # FastAPI 애플리케이션 인스턴스를 생성합니다
# # docs_url="/api-docs": API 문서의 경로를 /api-docs로 설정
# # openapi_url="/open-api-docs": OpenAPI 스키마의 경로를 /open-api-docs로 설정

# app = FastAPI(docs_url="/api-docs", openapi_url="/open-api-docs")

# # @app.get() 데코레이터는 HTTP GET 요청을 처리하는 엔드포인트를 정의합니다
# # "/user/{username}"에서 {username}은 경로 매개변수입니다
# # 사용자가 /user/john으로 접속하면 username="john"이 됩니다
# @app.get("/user/{username}")
# async def getUser(username: str):
#     # 함수는 비동기(async) 함수로 정의되어 있어서 여러 요청을 동시에 처리할 수 있습니다
#     # username 매개변수는 경로에서 추출된 문자열입니다
#     # 딕셔너리를 반환하면 FastAPI가 자동으로 JSON으로 변환합니다
#     return {"username": username}

# # 이 파일이 직접 실행될 때만 아래 코드가 실행됩니다
# if __name__ == "__main__":
#     # uvicorn 서버를 시작합니다
#     # "main:app": main.py 파일의 app 객체를 참조
#     # host="0.0.0.0": 모든 네트워크 인터페이스에서 접속 허용
#     # port=8000: 서버가 8000번 포트에서 실행
#     # reload=True: 코드 변경 시 자동으로 서버 재시작 (개발 모드)
#     uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

from fastapi import FastAPI
from src.routers.index import index_router
# swagger 문서는 /docs 경로로, openapi 문서는 /open-api-docs 경로로 설정한다
app = FastAPI(docs_url="/docs", openapi_url="/open-api-docs")

app.include_router(index_router, prefix="/api")

@app.get("/")
async def getHello():
    return "Hello World!"
