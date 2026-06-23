from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
import models, schemas
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)
app= FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/results")
def add_result(result: schemas.StudentResultSchema, db: Session= Depends(get_db)):
    existing= db.query(models.StudentResult).filter(models.StudentResult.matric_no == result.matric_no).first()
    if existing:
        raise HTTPException(status_code=400, detail= 'Student already exists!')
    new_student= models.StudentResult(name= result.name, matric_no= result.matric_no)
    new_student.set_subjects(result.subjects)
    db.add(new_student)
    db.commit()
    return {'message':'Result added!', 'data': result}

@app.get("/results/{matric_no}")
def get_result(matric_no: str, db: Session= Depends(get_db)):
    student= db.query(models.StudentResult).filter(models.StudentResult.matric_no == matric_no).first()
    if not student:
        raise HTTPException(status_code=404, detail='Student not found!')
    return student

@app.put("/results/{matric_no}")
def update_result(matric_no: str, result: schemas.StudentResultSchema, db: Session = Depends(get_db)):
    student= db.query(models.StudentResult).filter(models.StudentResult.matric_no == matric_no).first()
    if not student:
        raise HTTPException(status_code= 404, detail= "Student Not Found!")
    student.name= result.name
    student.set_subjects(result.subjects)
    db.commit()
    db.refresh(student)
    return {"message":"Result Updated!","data":result}

@app.delete("/results/{matric_no}")
def delete_student(matric_no: str, db: Session = Depends(get_db)):
    student= db.query(models.StudentResult).filter(models.StudentResult.matric_no == matric_no).first()
    if not student:
        raise HTTPException(status_code=404, detail= "Student does not exist!")
    db.delete(student)
    return {"message": "Student result deleted successfully"}