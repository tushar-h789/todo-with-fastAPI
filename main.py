from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()


# ------------- Pydantic models--------------------
class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    complete: bool = False


class Todo(TodoCreate):
    id: int


# ------------- In-memory "database" -----------------
todos: List[Todo] = []
next_id = 1


# ------------- CRUD Routes ----------------------
# Create a new todo
@app.post("/todos", response_model=Todo)
def create_todo(todo_data: TodoCreate):
    global next_id

    new_todo = Todo(
        id=next_id,
        title=todo_data.title,
        description=todo_data.description,
        complete=todo_data.complete,
    )
    next_id += 1
    todos.append(new_todo)
    return new_todo


# Read all todos
@app.get('/todos', response_model=List[Todo])
def get_todos():
    return todos

# Read a single todo by ID


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int):
    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


# Update a todo by ID
@app.put("/todos/{todo_id}", response_model=Todo)
def updae_todo(todo_id: int, updated_todo: TodoCreate):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            updated_todo = Todo(
                id=todo_id,
                title=updated_todo.title,
                description=updated_todo.description,
                complete=updated_todo.complete,
            )
            todos[index] = updated_todo
            return updated_todo
    raise HTTPException(status_code=404, detail="Todo not found")


# Delete a todo by ID
@app.delete('/todos/{todo_id}')
def delete_todo(todo_id: int):
    for index, todo in enumerate(todos):
        if todo.id == todo_id:
            todos.pop(index)
            return {"message": "Todo deleted successfully"}
    raise HTTPException(status_code=404, detail="Todo not found")


@app.get("/")
def read_root():
    return {"message": "Todo API is running!"}
