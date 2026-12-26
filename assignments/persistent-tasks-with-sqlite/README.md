# 📘 Assignment: Persistent Tasks with SQLite

## 🎯 Objective

Extend a FastAPI task API by storing tasks in a SQLite database so records remain available after the server restarts.

## 📝 Tasks

### 🛠️ Connect to SQLite

#### Description

Configure the application to open a SQLite database and create a tasks table when the application starts.

#### Requirements

Completed program should:

- Use the `sqlite3` module to connect to `tasks.db`.
- Create a `tasks` table with `id`, `title`, `description`, and `completed` columns.
- Initialize the table without overwriting existing records.

### 🛠️ Persist Task Data

#### Description

Update the API endpoints so new tasks are stored in SQLite and existing tasks are retrieved from the database.

#### Requirements

Completed program should:

- Add a `POST /tasks` endpoint that inserts a task and returns the saved record.
- Add a `GET /tasks` endpoint that reads and returns all saved tasks.
- Convert database rows into JSON objects.
- Return an appropriate JSON response for each endpoint.

### 🛠️ Verify Persistence

#### Description

Test the API, restart the FastAPI server, and confirm that previously created tasks remain available.

#### Requirements

Completed program should:

- Successfully create at least one task using `/docs`.
- Retrieve the task before restarting the server.
- Stop and restart the server.
- Retrieve the task again and confirm it is still present.
