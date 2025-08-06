from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Dict

app = FastAPI()

@app.get("/")
def home():
    return JSONResponse(
        content = {"message": "Hello, FastAPI!"},
        status_code = status.HTTP_200_OK
        )

@app.get("/api/data")
def get_data():
    return JSONResponse(
        content = {"message": "Hello, FastAPI!", "status": "success"},
        status_code = status.HTTP_200_OK
        )
    
# path parameter
# http://localhost:8000/hello/cjcho
@app.get("/hello/{name}")
def hello(name: str):
    return JSONResponse(
        content={"message": f"Hello, {name}!"},
        status_code = status.HTTP_200_OK
    )

# query parameter
# http://localhost:8000/hello?name=cjcho
@app.get("/hello")
def hello(name: str):
    return JSONResponse(
        content={"message": f"Hello, {name}!"},
        status_code = status.HTTP_200_OK
    )
# body parameter
class NameRequest(BaseModel):
    name: str

@app.post("/hello")
def hello(data: NameRequest):
    return JSONResponse(
        content={"message": f"Hello, {data.name}!"},
        status_code=status.HTTP_200_OK
    )

@app.post("/api/post")
async def handle_post(request: Request):
    data = await request.json()
    return JSONResponse(
        content={"received": data},
        status_code = status.HTTP_200_OK
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
    # 실행 명령어 uvicorn fastapi_server:app --reload