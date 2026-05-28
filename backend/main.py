from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI(
    title="Todo API",
    description="A simple todo API with in-memory storage",
    version="1.0.0"
)

# Enable CORS for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data Models
class TodoItem(BaseModel):
    title: str
    completed: bool = False

class Todo(TodoItem):
    id: int

# In-memory storage
todos_db: dict[int, Todo] = {}
next_id = 1

# Helper function to get next ID
def get_next_id() -> int:
    global next_id
    current_id = next_id
    next_id += 1
    return current_id

# Routes
@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Welcome to Todo API", "docs": "/docs"}

@app.get("/api/todos", response_model=List[Todo])
async def get_todos():
    """Get all todos"""
    return list(todos_db.values())

@app.get("/api/todos/{todo_id}", response_model=Todo)
async def get_todo(todo_id: int):
    """Get a specific todo"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todos_db[todo_id]

@app.post("/api/todos", response_model=Todo)
async def create_todo(todo: TodoItem):
    """Create a new todo"""
    todo_id = get_next_id()
    new_todo = Todo(id=todo_id, title=todo.title, completed=todo.completed)
    todos_db[todo_id] = new_todo
    return new_todo

@app.put("/api/todos/{todo_id}", response_model=Todo)
async def update_todo(todo_id: int, todo: TodoItem):
    """Update a todo"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    updated_todo = Todo(id=todo_id, title=todo.title, completed=todo.completed)
    todos_db[todo_id] = updated_todo
    return updated_todo

@app.delete("/api/todos/{todo_id}")
async def delete_todo(todo_id: int):
    """Delete a todo"""
    if todo_id not in todos_db:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    del todos_db[todo_id]
    return {"message": "Todo deleted successfully"}

@app.delete("/api/todos")
async def clear_todos():
    """Clear all todos"""
    global todos_db
    todos_db = {}
    return {"message": "All todos cleared"}

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
