from urllib import request

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/health")

def health():
        return {"message":"Working Good!"}



@app.get("/user/{user_id}")

def user(user_id: int):
    if (user_id == 1):
          return {"name":"ragulsri",
                  "data":{"age":20,
                          "skills":{"tools":["FastAPI","Pydandic","LLM","Python"]}}
                  }

    else:
          return {"user_id":"Invalid"}