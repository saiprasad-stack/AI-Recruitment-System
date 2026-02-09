from fastapi import FastAPI, UploadFile
from .resume_parser import extract_skills
from .matcher import calculate_match

app = FastAPI()

@app.post("/upload-resume/")
async def upload_resume(file: UploadFile):
    text = (await file.read()).decode("utf-8")
    skills = extract_skills(text)
    return {"skills": skills}

@app.post("/match/")
def match(job_skills: str, resume_skills: list):
    score = calculate_match(job_skills, resume_skills)
    return {"match_score": score}
@app.get("/")
def root():
    return {"message": "AI Recruitment Backend is running"}

