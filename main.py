from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

students = [
    {"id": 1, "code": "SV001", "name": "Nguyen Van A", "email": "a@gmail.com", "age": 20},
    {"id": 2, "code": "SV002", "name": "Tran Thi B", "email": "b@gmail.com", "age": 22},
    {"id": 3, "code": "SV003", "name": "Le Van C", "email": "c@gmail.com", "age": 18}
]
 
class student_template(BaseModel):
    id : int
    code : str
    name : str = Field(min_length=1)
    email : str = Field(min_length=1)
    age : int = Field(gt=0)

@app.post("/students",tags=["POST"], status_code=status.HTTP_201_CREATED)
def add_student(student: student_template):
    for item in students:
        if(item["id"] == student.id or item["code"] == student.code):
            raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE, detail="ID đã bị tồn tại !")
    new_student = {
        "id" : student.id,
        "code" : student.code,
        "name" : student.name,
        "email" : student.email,
        "age" : student.age
    }
    students.append(new_student)
    return {"status" : "Thành công !"}

@app.get("/students",tags=["GET"],status_code=status.HTTP_202_ACCEPTED)
def get_student_list(keyword:str | None = None , min_age : int | None = None , max_age : int | None = None):
    result = students
    if(keyword):
        keyword = keyword.lower()
        result = [s for s in result if keyword in s["name"].lower() 
                                            or keyword in s["code"].lower() 
                                            or keyword in s["email"].lower()]
    if min_age:
        result = [s for s in result if s["age"] >= min_age]
    if max_age:
        result = [s for s in result if s["age"] <= max_age]
            
    if (len(result) == 0):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Không tìm thấy học viên")
    return {"status": "Thành công", "data": result}
        
@app.get("/students/{student_id}",tags=["GET"],status_code=status.HTTP_202_ACCEPTED)
def get_student(student_id:int):
    student = [item for item in students if item["id"] == student_id]
    if (len(student) == 0):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail= "ko tim thay hoc sinh này")
    else:
        return { "status" : "tim thay", "data" : student}

@app.put("/students/{student_id}",tags=["PUT"],status_code=status.HTTP_202_ACCEPTED)
def put_student(student_id:int , update_student: student_template):
    for item in students:
        if(item["id"] == student_id):
            item.update(update_student.dict())
            return {"status" : "update thành công!"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="ko tim thay id")

@app.delete("/students/{student_id}",tags=["DELETE"],status_code=status.HTTP_202_ACCEPTED)
def delete_student(student_id:int):
    for item in students:
        if(item["id"] == student_id):
            students.remove(item)
            return {"status" : "xoa thanh công"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="ko tim thay id ")

