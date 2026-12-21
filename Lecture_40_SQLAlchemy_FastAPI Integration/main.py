from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from schema import StudentResponseSchema, StudentSchema
from database import get_db, engine
from models.students import Student, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get('/students', response_model=StudentResponseSchema)
def get_students(db: Session = Depends(get_db)):
    
    stmt = select(Student).order_by(Student.id).limit(10)
    result = db.scalars(stmt).all()

    print(result)
    if result is None or len(result) == 0:
        raise HTTPException(status_code=404, detail="No students found")
    return {
        'students': result
    }
    

@app.get('/students/{student_id}', response_model=StudentSchema)
def get_student_details(student_id: int, db: Session = Depends(get_db)):
    stmt = select(Student).where(Student.id == student_id)
    student = db.scalars(stmt).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return StudentSchema(id=student.id, name=student.name, email=student.email)