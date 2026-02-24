from fastapi import FastAPI, Path
#GET /items/{item_name}
#item_name: str & 최대 글자수(max_length) 6
#응답 형식 : {"id": ..., "name": ...}
app = FastAPI()

items = [
 {"id": "1", "name":"apple"},
 {"id": "2", "name":"banana"},
 {"id": "3", "name":"cherry"}
]

@app.get("/items/{item_name}")
def get_item_handler(
    item_name: str=Path(..., max_length=6)
):
    return {"item_name": item_name}