from fastapi import FastAPI, Path, Query

users = [
    {"id":1, "name":"alex"},
    {"id":2, "name":"bob"},
    {"id":3, "name":"chris"},
]

app = FastAPI()

#전체 사용자 조회 API
@app.get("/users")
def get_users_handlers():
    return users

#단일 사용자 조회 API
# {user_id}번 사용자 조회 API
# Path + Parameter 동적으로 바뀌는 값을 한 번에 처리
#Path Parameter type hint 명시한 타입에 맞는지 검사와 보장

# ?field = id -> id 값만 반환
# ?field = name -> name 값만 반환
# 없으면 -> id, name 반환
#http -> /users/abc -> if isinstance
#회원 검색 API
@app.get("/users/search/")
def search_user_handler(
    name:str = Query(..., min_length=2) #필수값(required) 
    age: int = Query(None, ge=1) # default 값 지정 -> 선택적(optional)
):
    return{"name": name,"age":age}

@app.get("/users/{user_id}")
def get_user_handler(
    user_id: int = Path(..., ge=1, description="사용자의 ID"), #greater than or equal to
    field: str = Query(None, description="출력할 필드 선택(id 또는 name)")
):
    user = users[user_id - 1]
    if field in ("id", "name"):
        return {field: user[field]}
    return user

# gt 초과
# ge 이상
# lt 미만
# le 이하
# max_digits 최대 자리수

# @app.get("/users/{user_id}")
# def get_user_hander(user_id: int):
#     #1, 2, 3, 4
#     #0, -1, -2, ...
#     if user_id < 1:
#         return {"msg":"잘못된 user_id 값입니다."}
#     return users[user_id - 1]

#GET /users/1
#GET /users/2

#HTTP Method: GET, POST, PUT, PATCH, DELETE

# 1번 댓글(comment) 조회
# GET / comments/1

# 10번 댓글 삭제
# DELETE /comments / 10

#새로운 댓글 생성
# POST /comments

# 요청 = HTTP Method(동작, verb) + URL(대상, object)

#Query Parameter
#google.com/search ?q=python
# -> ?key=value 형태로 Path 뒤에 붙는 값
