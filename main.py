
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

# Create FastAPI application
app = FastAPI(title="Student Management API")


# Define the structure of student data
class Student(BaseModel):
    name: str
    age: int
    course: str


# Temporary student database
students = {
    1: {"name": "Rahul", "age": 22, "course": "Python"},
    2: {"name": "Priya", "age": 21, "course": "Java"}
}


# HOME PAGE
@app.get("/")
def home():
    return {"message": "Welcome to Student Management API"}


# GET ALL STUDENTS
@app.get("/students")
def get_students():
    return students


# GET STUDENT BY ID
@app.get("/students/{student_id}")
def get_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return students[student_id]


# ADD A NEW STUDENT
@app.post("/students/{student_id}")
def add_student(student_id: int, student: Student):

    if student_id in students:
        raise HTTPException(
            status_code=400,
            detail="Student already exists"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student added successfully",
        "student": students[student_id]
    }


# UPDATE STUDENT DETAILS
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    students[student_id] = student.model_dump()

    return {
        "message": "Student updated successfully",
        "student": students[student_id]
    }


# DELETE A STUDENT
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    del students[student_id]

    return {
        "message": "Student deleted successfully"
    }
