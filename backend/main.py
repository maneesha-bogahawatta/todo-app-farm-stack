from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sqlite3
from datetime import datetime
import os
import json

app = FastAPI(title="Todo API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# SQLite database setup
DATABASE_FILE = "todos.db"

def init_db():
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            completed BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

# Initialize database
init_db()

# Pydantic models
class TodoBase(BaseModel):
    title: str
    description: Optional[str] = None
    completed: bool = False

class TodoCreate(TodoBase):
    pass

class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None

class Todo(TodoBase):
    id: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

# API Routes
@app.get("/")
def root():
    return {"message": "Todo API is running!"}

@app.get("/todos", response_model=List[Todo])
def get_todos():
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    
    todos = []
    for row in rows:
        todo = {
            "id": str(row[0]),
            "title": row[1],
            "description": row[2],
            "completed": bool(row[3]),
            "created_at": row[4],
            "updated_at": row[5]
        }
        todos.append(Todo(**todo))
    return todos

@app.post("/todos", response_model=Todo)
def create_todo(todo: TodoCreate):
    conn = sqlite3.connect(DATABASE_FILE)
    cursor = conn.cursor()
    
    now = datetime.utcnow().isoformat()
    cursor.execute(
        "INSERT INTO todos (title, description, completed, created_at, updated_at) VALUES (?, ?, ?, ?, ?)",
        (todo.title, todo.description, todo.completed, now, now)
    )
    
    todo_id = cursor.lastrowid
    conn.commit()
    conn.close()
    
    return Todo(
        id=str(todo_id),
        title=todo.title,
        description=todo.description,
        completed=todo.completed,
        created_at=now,
        updated_at=now
    )

@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: str):
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM todos WHERE id = ?", (int(todo_id),))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            todo = {
                "id": str(row[0]),
                "title": row[1],
                "description": row[2],
                "completed": bool(row[3]),
                "created_at": row[4],
                "updated_at": row[5]
            }
            return Todo(**todo)
        else:
            raise HTTPException(status_code=404, detail="Todo not found")
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid todo ID")

@app.put("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: str, todo_update: TodoUpdate):
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        
        # Check if todo exists
        cursor.execute("SELECT * FROM todos WHERE id = ?", (int(todo_id),))
        if not cursor.fetchone():
            conn.close()
            raise HTTPException(status_code=404, detail="Todo not found")
        
        # Build update query
        update_fields = []
        values = []
        
        if todo_update.title is not None:
            update_fields.append("title = ?")
            values.append(todo_update.title)
        
        if todo_update.description is not None:
            update_fields.append("description = ?")
            values.append(todo_update.description)
        
        if todo_update.completed is not None:
            update_fields.append("completed = ?")
            values.append(todo_update.completed)
        
        if update_fields:
            update_fields.append("updated_at = ?")
            values.append(datetime.utcnow().isoformat())
            values.append(int(todo_id))
            
            cursor.execute(
                f"UPDATE todos SET {', '.join(update_fields)} WHERE id = ?",
                values
            )
            conn.commit()
        
        # Get updated todo
        cursor.execute("SELECT * FROM todos WHERE id = ?", (int(todo_id),))
        row = cursor.fetchone()
        conn.close()
        
        todo = {
            "id": str(row[0]),
            "title": row[1],
            "description": row[2],
            "completed": bool(row[3]),
            "created_at": row[4],
            "updated_at": row[5]
        }
        return Todo(**todo)
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid todo ID")

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: str):
    try:
        conn = sqlite3.connect(DATABASE_FILE)
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM todos WHERE id = ?", (int(todo_id),))
        deleted_count = cursor.rowcount
        conn.commit()
        conn.close()
        
        if deleted_count == 0:
            raise HTTPException(status_code=404, detail="Todo not found")
        
        return {"message": "Todo deleted successfully"}
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid todo ID")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
