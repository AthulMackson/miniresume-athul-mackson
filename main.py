from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from typing import List

app = FastAPI()

# In-memory storage
resumes = []

class Resume(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=10, max_length=15)
    skills: List[str]
    experience: int = Field(..., ge=0)

@app.get("/health", status_code=status.HTTP_200_OK)
def health_check():
    return {"status": "ok"}

@app.post("/resumes", status_code=201)
def create_resume(resume: Resume):
    resume_dict = resume.model_dump()
    resumes.append(resume_dict)
    return {
        "message": "Resume added successfully",
        "data": resume_dict
    }

@app.get("/resumes", status_code=status.HTTP_200_OK)
def get_resumes():
    return resumes
