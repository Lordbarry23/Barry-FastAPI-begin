from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()

DATA_FILE = "students.json"

{
  "name": "Alice",
  "subject_scores": {
    "Math": 75,
    "English": 60,
    "Science": 80
  },
  "average": 71.67,
  "grade": "B"
}


class Student(BaseModel):
    name: str
    subject_scores: dict
    average: float   
    grade: str             


def load_students():
    """Load students from file"""
    if not os.path.exists(DATA_FILE):
        return {}
    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

def save_students(students):
    """Save students to file"""
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(students, f, indent=4)
    except:
        raise HTTPException(status_code=500, detail="Could not save data")

# database
students_db = load_students()


@app.post("/students/")
def add_student(student: Student):
    if student.name in students_db:
        raise HTTPException(status_code=400, detail="Student already exists")

    students_db[student.name] = {
        "subject_scores": student.subject_scores,
        "average": student.average,
        "grade": student.grade
    }
    save_students(students_db)

    return {"message": "Student added", "data": students_db[student.name]}


@app.get("/students/{name}")
def get_student(name: str):
    try:
        student = students_db[name]
        return {"name": name, **student}
    except KeyError:
        raise HTTPException(status_code=404, detail="Student not found")


@app.get("/students/")
def get_all_students():
    if not students_db:
        raise HTTPException(status_code=404, detail="No students found")
    return students_db
