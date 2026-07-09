from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    grade: str


students = []


@app.post("/students", summary="Create a student")
def create_student(student_data: Student):
    students.append(student_data.dict())
    return {
        "message": "Student created",
        "student": student_data.dict(),
        "example_payload": {
            "name": "shivam",
            "age": 19,
            "grade": "A"
        }
    }


@app.get("/students")
def get_students():
    return students

@app.post("/students", summary="Create a student")
def create_student(student_data: Student):
    students.append(student_data.dict())
    return {
        "message": "Student created",
        "student": student_data.dict(),
        "example_payload": {
            "name": "AB",
            "age": 20,
            "grade": "A"
        }
    }

@app.post("/students", summary="Create a student")
def create_student(student_data: Student):
    students.append(student_data.dict())
    return {
        "message": "Student created",
        "student": student_data.dict(),
        "example_payload": {
            "name": "FT",
            "age": 18,
            "grade": "A"
        }
    }