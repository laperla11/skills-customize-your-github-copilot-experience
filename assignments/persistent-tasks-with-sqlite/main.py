import sqlite3

from fastapi import FastAPI
from pydantic import BaseModel


DATABASE = "tasks.db"

app = FastAPI()


class Task(BaseModel):
    title: str
    description: str
    completed: bool = False


def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DATABASE)


def initialize_database() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                completed INTEGER NOT NULL
            )
            """
        )


initialize_database()
