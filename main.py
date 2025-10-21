from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse, JSONResponse
from pydantic import BaseModel, HttpUrl
from sqlalchemy import create_engine, Column, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import shortuuid
import aiohttp


app = FastAPI(title="Async URL Shortener Service")

# --- Database setup ---
SQLALCHEMY_DATABASE_URL = "sqlite:///./urls.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

class URL(Base):
    __tablename__ = "urls"
    id = Column(String, primary_key=True, index=True)
    target_url = Column(String, nullable=False)

Base.metadata.create_all(bind=engine)

# --- Request schema ---
class URLRequest(BaseModel):
    url: HttpUrl

# --- 1. Create short URL ---
@app.post("/", status_code=201)
def create_short_url(request: URLRequest):
    db = SessionLocal()
    short_id = shortuuid.uuid()[:8]
    new_url = URL(id=short_id, target_url=str(request.url))
    db.add(new_url)
    db.commit()
    db.refresh(new_url)
    return {"short_url": f"http://127.0.0.1:8080/{short_id}"}

# --- 2. Redirect to original ---
@app.get("/{short_id}")
def redirect_to_original(short_id: str):
    db = SessionLocal()
    db_url = db.query(URL).filter(URL.id == short_id).first()
    if not db_url:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(url=db_url.target_url, status_code=307)

# --- 3. Async fetch endpoint ---
@app.get("/fetch")
async def fetch_url_data(url: str):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            text = await response.text()
            return JSONResponse({
                "url": url,
                "status": response.status,
                "data": text[:500]  # limit output size
            })

