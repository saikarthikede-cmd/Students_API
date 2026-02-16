from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from Database import engine, SessionLocal
import Models, Schemas

Models.Base.metadata.create_all(bind=engine)
app = FastAPI()

def get_db():
    db = SessionLocal()
    try: yield db
    finally: db.close()

@app.post("/students")
def create_student(d: Schemas.StudentCreate, db: Session = Depends(get_db)):
    s = Models.Student(**d.dict()); db.add(s); db.commit(); return s

@app.post("/courses")
def create_course(d: Schemas.CourseCreate, db: Session = Depends(get_db)):
    c = Models.Course(**d.dict()); db.add(c); db.commit(); return c

@app.post("/enrollments")
def enroll(d: Schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    e = Models.Enrollment(**d.dict()); db.add(e); db.commit(); return {"msg":"done"}

@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):
    s = db.get(Models.Student, id)
    return {"id":s.id,"name":s.name,"email":s.email,
            "courses":[e.course for e in s.enrollments]} if s else {"msg":"not found"}
