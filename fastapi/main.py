from fastapi import FastAPI
from db import *

app = FastAPI()

#@app.get("/")
#async def root():
#return {"message": "Neth Sopheaktra"}
#@app.post("/")
#async def create_item(name : str, age : int):
#return {"name": name, "age": age}


@app.post("/create_user")
async def _(username, password):
    await create_user(username, password)
    return "create"

@app.post("/read_user")
async def _():
    result = await read_user()
    return result


@app.post("/update_user")
async def _(id, username, password):
    await update_user(id, username, password)
    return "update"


@app.post("/delete_user")
async def _(id):
    await delete_user(id)
    return "delete"
