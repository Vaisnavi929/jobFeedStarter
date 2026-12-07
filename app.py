from pathlib import Path
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from jobfeed.feed import load, search

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "jobs.json"
INDEX_PATH = BASE_DIR / "index.html"

app = FastAPI(title="Fresher Job Feed API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/")
def serve_frontend():
    return FileResponse(INDEX_PATH)


@app.get("/data/jobs.json")
def serve_jobs_json():
    return FileResponse(DATA_PATH, media_type="application/json")


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None),
    q: str | None = Query(default=None),
    fresher_only: bool = Query(default=True),
):
    jobs = load(str(DATA_PATH))
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)