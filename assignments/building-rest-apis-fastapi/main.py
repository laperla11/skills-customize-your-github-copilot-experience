from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()


class Task(BaseModel):
    title: str
    description: str
    completed: bool = False


tasks: list[Task] = []
