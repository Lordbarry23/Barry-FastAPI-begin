from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os

app = FastAPI()

NOTES_DIR = "notes"


if not os.path.exists(NOTES_DIR):
    os.makedirs(NOTES_DIR)


{
  "title": "ShoppingList",
  "content": "Buy milk, eggs, and bread"
}


class Note(BaseModel):
    title: str
    content: str


@app.post("/notes/")
def create_note(note: Note):
    """Create a new note and save as a file"""
    file_path = os.path.join(NOTES_DIR, f"{note.title}.txt")

    if os.path.exists(file_path):
        raise HTTPException(status_code=400, detail="Note already exists")

    try:
        with open(file_path, "w") as f:
            f.write(note.content)
    except:
        raise HTTPException(status_code=500, detail="Error saving note")

    return {"message": "Note created successfully", "title": note.title}


@app.get("/notes/{title}")
def read_note(title: str):
    """Read a note by title"""
    file_path = os.path.join(NOTES_DIR, f"{title}.txt")

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Note not found")

    try:
        with open(file_path, "r") as f:
            content = f.read()
    except:
        raise HTTPException(status_code=500, detail="Error reading note")

    return {"title": title, "content": content}


@app.post("/notes/{title}")
def update_note(title: str, note: Note):
    """Update a note's content"""
    file_path = os.path.join(NOTES_DIR, f"{title}.txt")

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Note not found")

    try:
        with open(file_path, "w") as f:
            f.write(note.content)
    except:
        raise HTTPException(status_code=500, detail="Error updating note")

    return {"message": "Note updated successfully", "title": title}


@app.delete("/notes/{title}")
def delete_note(title: str):
    """Delete a note"""
    file_path = os.path.join(NOTES_DIR, f"{title}.txt")

    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Note not found")

    try:
        os.remove(file_path)
    except:
        raise HTTPException(status_code=500, detail="Error deleting note")

    return {"message": "Note deleted successfully", "title": title}

