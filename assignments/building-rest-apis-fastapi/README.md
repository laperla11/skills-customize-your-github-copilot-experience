# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI and learn how to define routes, validate request data, and return HTTP responses.

## 📝 Tasks

### 🛠️ Create the API and a Task Model

#### Description

Set up a FastAPI application and define the data structure used to represent tasks.

#### Requirements

Completed program should:

- Import and create a `FastAPI` application instance.
- Define a Pydantic model named `Task` with `title`, `description`, and `completed` fields.
- Set `completed` to `False` by default.
- Store task data in an in-memory Python list.

### 🛠️ Implement Task Routes

#### Description

Create API endpoints that allow students to list and create tasks.

#### Requirements

Completed program should:

- Add a `GET /tasks` endpoint that returns all tasks.
- Add a `POST /tasks` endpoint that accepts a `Task` and adds it to the list.
- Use FastAPI's automatic request and response validation.
- Return an appropriate JSON response for each endpoint.

### 🛠️ Run and Test the API

#### Description

Start the FastAPI server and test the API endpoints with an interactive documentation page or API client.

#### Requirements

Completed program should:

- Run with `uvicorn main:app --reload`.
- Use `/docs` to view and test the API.
- Successfully create a task with `POST /tasks`.
- Successfully retrieve the created task with `GET /tasks`.
