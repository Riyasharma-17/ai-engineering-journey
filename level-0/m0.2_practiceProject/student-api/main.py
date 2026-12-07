# Build a Student API

## Requirements:
# 1. Create a FastAPI application.
# 2. Create POST /students.
# 3. Accept name and age in JSON.
# 4. Return a generated ID of 101.
# 5. Return status code 201.
# 6. Create GET /students/101 that returns the student details.
# 7. Return 404 if the requested student doesn't exist.

#------------------------------------------------------------------------------------

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int

students = {}

@app.post("/students",status_code=201)
def create_students(student:Student):
    student_id = 101

    students[student_id] = {
        "id":student_id,
        "name":student.name,
        "age":student.age
    }

@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]