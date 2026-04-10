from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import Column, Integer, String, Text, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .celery_app import celery

# --- CONFIGURATION ---
# Switching to SQLite to bypass Docker Postgres issues
DATABASE_URL = "sqlite:///./abhimanyu.db"

app = FastAPI(title="Abhimanyu Core API")

# --- CORS SETUP ---
# Wide-open permissions to ensure React can always connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- DATABASE ENGINE ---
# check_same_thread=False is required for SQLite to work with FastAPI
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# --- MODELS ---
class ScanResult(Base):
    __tablename__ = "scan_results"
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String)
    summary = Column(Text)

# Automatically create the abhimanyu.db file on startup
Base.metadata.create_all(bind=engine)

class ScanRequest(BaseModel):
    url: str

# --- API ENDPOINTS ---

@app.get("/")
def read_root():
    return {"status": "Abhimanyu API is Online", "database": "SQLite"}

@app.post("/api/scan")
async def start_scan(request: ScanRequest):
    # This hands the URL to the Celery worker
    celery.send_task("tasks.full_scan_sequence", args=[request.url])
    return {"status": "Mission Deployed", "target": request.url}

@app.get("/api/results")
async def get_results():
    db = SessionLocal()
    try:
        # Fetching all reports, newest first
        results = db.query(ScanResult).order_by(ScanResult.id.desc()).all()
        return results
    finally:
        db.close()