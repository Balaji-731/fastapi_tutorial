from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
from typing import Optional

app=FastAPI()

def load_students():
    with open("students.json", "r") as f:
            return json.load(f)

@app.get("/")
def home():
    return{"message":"Student API"}

class Student(BaseModel):
    name:str
    age:int
    grade:str

class UpdateStudent(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = None
    grade: Optional[str] = None

@app.post("/students/{student_id}")
def create_student(student_id:str, student:Student):
    students = load_students()
    if student_id in students:
        raise HTTPException(status_code=400, detail="student already exists")
    students[student_id]=student.model_dump()
    with open("students.json", "w") as f:
        json.dump(students, f)
    return{"message":"student added succesfully"}

@app.get("/students")
def get_students():
    students = load_students()
    return students

@app.get("/students/{student_id}")
def get_student(student_id:str):
    students = load_students()
    if student_id not in students:
        raise HTTPException(status_code=404, detail="student not found")
    return students[student_id]

@app.put("/students/{student_id}")
def update_student(student_id: str, student: UpdateStudent):

    students = load_students()
    if student_id not in students:
        raise HTTPException(status_code=404, detail="student not found")
    existing_student = students[student_id]
    updated_data = student.model_dump(exclude_unset=True)
    existing_student.update(updated_data)
    students[student_id] = existing_student
    with open("students.json", "w") as f:
        json.dump(students, f)
    return {
        "message": "student updated successfully",
    }

@app.delete("/students/{student_id}")
def delete_student(student_id:str):
    students = load_students()
    if student_id not in students:
        raise HTTPException(status_code=404, detail="student not found")
    del students[student_id]
    with open("students.json", "w") as f:
        json.dump(students, f)
    return{"message":"student deleted succesfully"}
