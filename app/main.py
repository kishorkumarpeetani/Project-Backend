from fastapi import FastAPI, UploadFile, File
import shutil
import os

from app.skill_extraction.resume_parser import parse_resume
from app.skill_extraction.extractor import extract_skills

app = FastAPI()

UPLOAD_FOLDER = "temp"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
def home():
    return {"message": "AI Career Service Running 🚀"}


@app.post("/extract-skills")
async def extract_skills_api(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        text = parse_resume(file_path)

        if not text.strip():
            return {"error": "No text extracted. Possibly scanned PDF."}

        skills = extract_skills(text)

        return {
            "message": "Skills extracted successfully",
            "skills": skills,
            "total_skills_found": sum(len(v) for v in skills.values())
        }

    except Exception as e:
        return {"error": str(e)}

    finally:
        if os.path.exists(file_path):
            os.remove(file_path)