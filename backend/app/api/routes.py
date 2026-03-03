from fastapi import APIRouter, File, UploadFile, HTTPException
from ..models.schemas import MatchResponse
from ..services.parser import parse_resume
from ..services.skill_extractor import extract_skills
from ..services.matcher import compute_scores, generate_suggestions
from ..services.storage import save_result

router = APIRouter()

@router.post("/match", response_model=MatchResponse)
async def match_resume(job_description: str, file: UploadFile = File(...)):
    try:
        file_bytes = await file.read()
        resume_text, file_type = parse_resume(file_bytes, file.filename)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    if len(resume_text) < 50 or len(job_description) < 30:
        raise HTTPException(status_code=400, detail="Resume/JD text too short.")

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)

    score, semantic, skill, missing = compute_scores(
        resume_text=resume_text,
        jd_text=job_description,
        resume_skills=resume_skills,
        jd_skills=jd_skills
    )

    suggestions = generate_suggestions(missing, score)

    stored_id = save_result({
        "filename": file.filename,
        "score": score,
        "semantic": semantic,
        "skill": skill,
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "missing": missing,
        "suggestions": suggestions,
    })

    return MatchResponse(
        match_score=score,
        semantic_score=semantic,
        skill_score=skill,
        extracted_skills={"resume": resume_skills, "jd": jd_skills},
        missing_skills=missing,
        suggestions=suggestions,
        stored_id=stored_id
    )