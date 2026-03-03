from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .api.routes import router
from .services.skill_extractor import load_skill_seed
from .services.storage import init_mongo

app = FastAPI(title="Resume–Job Matching ATS API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # lock this down in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    load_skill_seed("app/data/skills_seed.txt")
    # optional: enable if you set MONGO_URI
    import os
    uri = os.getenv("MONGO_URI")
    if uri:
        init_mongo(uri)

app.include_router(router, prefix="/api")