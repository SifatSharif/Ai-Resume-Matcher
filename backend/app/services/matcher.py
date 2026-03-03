from typing import Dict, List, Tuple
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

_model = None

def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        # good default; you can swap later
        _model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return _model

def compute_scores(resume_text: str, jd_text: str,
                   resume_skills: List[str], jd_skills: List[str]) -> Tuple[int, float, float, List[str]]:
    semantic = _semantic_similarity(resume_text, jd_text)  # 0..1
    skill = _skill_overlap(resume_skills, jd_skills)       # 0..1

    final = int(round((0.7 * semantic + 0.3 * skill) * 100))
    missing = sorted(list(set(jd_skills) - set(resume_skills)))

    return final, float(semantic), float(skill), missing

def _semantic_similarity(a: str, b: str) -> float:
    model = get_model()
    emb = model.encode([a, b], normalize_embeddings=True)
    sim = float(cosine_similarity([emb[0]], [emb[1]])[0][0])
    # clamp
    return max(0.0, min(1.0, sim))

def _skill_overlap(resume_skills: List[str], jd_skills: List[str]) -> float:
    jd = set(jd_skills)
    if not jd:
        return 0.0
    rs = set(resume_skills)
    return len(rs.intersection(jd)) / len(jd)

def generate_suggestions(missing_skills: List[str], score: int) -> List[str]:
    sugg = []
    if missing_skills:
        top = ", ".join(missing_skills[:8])
        sugg.append(f"Add or highlight these skills (if you truly have them): {top}")
        sugg.append("Mirror the job description wording in your bullet points (truthfully).")
    if score < 60:
        sugg.append("Rewrite experience bullets using: Action verb + impact metric + tech stack.")
        sugg.append("Move your strongest relevant projects above less relevant ones.")
    if 60 <= score < 80:
        sugg.append("Add 2–3 targeted keywords in your summary and project descriptions.")
    if score >= 80:
        sugg.append("You’re close—focus on clarity, quantified impact, and ATS-friendly formatting.")
    return sugg