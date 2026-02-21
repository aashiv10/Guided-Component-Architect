from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
import os

from .self_corrector import agentic_loop_create, agentic_loop_edit
from .memory_store import get_last_code, set_last_code

app = FastAPI(title="Guided Component Architect")

# Allow frontend on Vercel/localhost to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # for demo; you can restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------- Schemas ----------
class GenerateReq(BaseModel):
    prompt: str = Field(..., min_length=3, max_length=2000)
    max_attempts: int = Field(2, ge=1, le=3)
    session_id: Optional[str] = None

class EditReq(BaseModel):
    instruction: str = Field(..., min_length=3, max_length=2000)
    max_attempts: int = Field(2, ge=1, le=3)
    session_id: str

class GenerateRes(BaseModel):
    valid: bool
    attempts: int
    errors_by_attempt: List[List[str]]
    component_code: str
    session_id: str

# ---------- Routes ----------
@app.get("/")
def root():
    return {"message": "Server running. Open /docs to test."}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/generate", response_model=GenerateRes)
def generate(req: GenerateReq):
    """
    Create a new component. If session_id not provided, creates one.
    Stores last code in memory for follow-up edits.
    """
    try:
        session_id = req.session_id or str(uuid.uuid4())
        code, valid, attempts, errors_by_attempt = agentic_loop_create(req.prompt, req.max_attempts)
        set_last_code(session_id, code)

        return GenerateRes(
            valid=valid,
            attempts=attempts,
            errors_by_attempt=errors_by_attempt,
            component_code=code,
            session_id=session_id
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/edit", response_model=GenerateRes)
def edit(req: EditReq):
    """
    Follow-up edit. Requires session_id.
    """
    try:
        existing = get_last_code(req.session_id)
        if not existing:
            raise HTTPException(status_code=404, detail="No previous component found for this session_id.")

        code, valid, attempts, errors_by_attempt = agentic_loop_edit(existing, req.instruction, req.max_attempts)
        set_last_code(req.session_id, code)

        return GenerateRes(
            valid=valid,
            attempts=attempts,
            errors_by_attempt=errors_by_attempt,
            component_code=code,
            session_id=req.session_id
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/export")
def export(req: GenerateReq):
    """
    Generates code, saves it, and returns it as a downloadable file.
    """
    try:
        session_id = req.session_id or str(uuid.uuid4())
        code, valid, attempts, errors_by_attempt = agentic_loop_create(req.prompt, req.max_attempts)
        set_last_code(session_id, code)

        filename = "generated.component.ts"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(code)

        # Download response
        return FileResponse(
            path=filename,
            media_type="text/plain",
            filename=filename
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))