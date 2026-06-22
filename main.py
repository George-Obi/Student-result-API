from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app= FastAPI()

result_db: dict = {}

class StudentResult(BaseModel):
    name: str
    matric_no: str
    subjects: dict


@app.post("/results")
def add_result(result: StudentResult):
    if result.matric_no in result_db:
        raise HTTPException(status_code=400, detail= 'Student already exists!')
    result_db[result.matric_no]= result
    return {'message':'Result added!', 'data': result}

@app.get("/results/{matric_no}")
def get_result(matric_no: str):
    if matric_no not in result_db:
        raise HTTPException(status_code=404, detail='Student not found!')
    return result_db[matric_no]

@app.put("/results/{matric_no}")
def update_result(matric_no: str, result: StudentResult):
    if matric_no not in result_db:
        raise HTTPException(status_code= 404, detail="Student not found")
    result_db[matric_no]= result
    return {"message": "result updated", "data": result}

@app.delete("/results/{matric_no}")
def delete_student(matric_no: str):
    if matric_no not in result_db:
        raise HTTPException(status_code=404, detail= "Student does not exist!")
    del result_db[matric_no]
    return {"message": "Student result deleted successfully"}