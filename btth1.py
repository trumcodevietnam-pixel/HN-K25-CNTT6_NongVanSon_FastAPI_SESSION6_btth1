from fastapi import FastAPI
from pydantic import BaseModel, Field

class CreateCourses(BaseModel):
    id:int
    code:str
    name:str
    duration:int
    fee:float

class UpdateCourses(BaseModel):
    code:str
    name:str
    duration:int
    fee:float

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.get("/courses")
def get_courses():
    return {
        "data": courses
    }


@app.get("/course/{course_id}")
def get_course_by_id(course_id:int):
    for c in courses:
        if course_id == c["id"]:
            return {
                "data":c
            }
        
    return {
        "message": "Ko tìm thấy",
        "data": None
    }

@app.post("/courses")
def create_course(new_courses: CreateCourses):
    courses.append({
        "id": new_courses.id, 
        "code": new_courses.code, 
        "name": new_courses.name, 
        "duration": new_courses.duration, 
        "fee": new_courses.fee
    })

    return {
        "data": new_courses
    }

@app.put("/courses/{course_id}")
def update_course(course_id: int, new_courses: UpdateCourses):
    for c in courses:
        if course_id == c["id"]:
            c["code"] = new_courses.code
            c["name"] = new_courses.name
            c["duration"] = new_courses.duration
            c["fee"] = new_courses.fee

            return {
                "message": "Cập nhật thành công",
                "data": c
            }
        
    return {
        "message": "Cập nhật thất bại",
        "data": None
    }

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for c in courses:
        if course_id == c["id"]:
            courses.remove(c)

            return {
                "message": "Xóa thành công",
                "data": c
            }
        
    return {
        "message": "Không tìm thấy id"
    }

@app.get("/courses/search")
def search_courses(keyword:str = "", min_fee:float = 0, max_fee:float = float("inf")):
    filter_courses = []

    for c in courses:
        if (
            keyword.lower() in c["code"].lower()
            or keyword.lower() in c["name"].lower()
        ) and min_fee <= c["fee"] <= max_fee:
            filter_courses.append(c)

    return {
        "message": "Tìm thấy" if filter_courses else "Không tìm được",
        "data": filter_courses
    }