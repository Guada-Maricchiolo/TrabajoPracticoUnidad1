from fastapi import FastAPI

app = FastAPI()


@app.get("/items/me")
async def read_user_me():
    return {"user": "current"}

@app.get("/items/{user_id:}")
async def read_user(user_id: int):
    return {"user_id": user_id}

