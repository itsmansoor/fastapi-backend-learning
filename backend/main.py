from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Temporary database
students = []

# Model
class Student(BaseModel):
    name: str
    age: int

# CREATE
@app.post("/students")
def create_student(student: Student):
    students.append(student)
    return {
        "message": "Student added",
        "data": student
    }

# READ
@app.get("/students")
def get_students():
    return students

# UPDATE
@app.put("/students/{index}")
def update_student(index: int, student: Student):
    students[index] = student
    return {
        "message": "Student updated",
        "data": student
    }

# DELETE
@app.delete("/students/{index}")
def delete_student(index: int):
    deleted_student = students.pop(index)
    
    return {
        "message": "Student deleted",
        "data": deleted_student
    }