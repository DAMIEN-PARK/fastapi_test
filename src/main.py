from fastapi import FastAPI, Body, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database.connection import get_db
from database.orm import ToDo
from database.repository import get_todos
from typing import List

# 루트패스 Get요청 보내는
app = FastAPI()


@app.get("/")
def health_check_handler():
    return {"ping" : "pong"}

todo_data = {
    1: {
        "id" : 1.,
        "contents" : "FAST API test 하기1",
        "is_done" : True,

    },
    2: {
        "id": 2.,
        "contents": "test 2",
        "is_done": False,
    },
    3: {
        "id": 3.,
        "contents": "test 3",
        "is_done": False,
    },
}


@app.get("/todos", status_code=200)    # 메서드 매핑 에 적용 status코드는 기본적으로 200이 적용돼있음
def get_todos_handler(
        order:str | None = None,
        session : Session = Depends(get_db)):   # session을 이용해서 데이터 조회

    #
    todos:List[ToDo] = get_todos(session=session)    # ToDo 객체만을 담은 리스트
    if order =="DESC":
        return todos[::-1]    ## desc 인 경우 역정렬
    return todos



# 쿼리 파라미터  ?order=DESC 처럼 추가적인 정렬/특정 query=apple 특정 단어 찾기
##  인자로 전달 할수 있음 def

# 17. GET 단일조회

@app.get("/todos/{todo_id}", status_code=200)    # path로 이용할 수 있음
def get_todo_handler(todo_id:int):    # {todo_id} 이걸 인자로 받을 수 잇음.
    todo = todo_data.get(todo_id)
    if todo:
        return todo
    raise HTTPException(status_code=404, detail="Todo not found")    # exception을 발생시켜줘야함



# 18. POST 생성
## from pydantic import BaseModel
class CreateToDoRequest(BaseModel):    # basemodel을 상속받아 만들어줌
    id: int
    contents:str
    is_done: bool

@app.post("/todos", status_code=201)
def create_todo_handler(request: CreateToDoRequest):    # 리퀘스트 바디를 creatTodorequest에 FastAPI가 알아서 처리해줌
    todo_data[request.id] =request.model_dump()    # value로 딕셔너리인데 새로운 클래스 객체라서 dict 메서드로 이용 basemodel에 규정돼 있음
    return todo_data[request.id]


# 19. 수정
## ID=3인 투두의 완료 상태가 true로 업데이트
@app.patch("/todos/{todo_id}", status_code=200)
def update_todo_handler(
    todo_id : int,
    is_done : bool = Body(..., embed=True),
):
    # todo 조회
    todo = todo_data.get(todo_id)
    if todo:
        todo["is_done"] = is_done
        return todo
    raise HTTPException(status_code=404, detail="Todo not found")

# 20. 삭제
@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo_handler(todo_id:int):
    todo = todo_data.pop(todo_id,None)
    if todo:
        return
    raise HTTPException(status_code=404, detail="Todo not found")
    # pop 이후 남은 데이터 리턴
    # return 하는 값이 없음

