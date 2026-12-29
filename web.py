import asyncio
import json
import logging
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Optional, Dict, Any, List

from fastapi import FastAPI, HTTPException, UploadFile, File, BackgroundTasks
from fastapi.responses import HTMLResponse, FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn

from config import AppConfig, StageConfig
from agent.core import CliAgent
from agent.state import state_path_for_session, load_state, save_state, AgentState

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("web_agent")

app = FastAPI(title="Energy Flexibility Agent UI")

# Global agent instance and lock for serialization
config = AppConfig()
agent: Optional[CliAgent] = None
agent_lock = asyncio.Lock()

def get_agent() -> CliAgent:
    global agent
    if agent is None:
        agent = CliAgent(config, emit_session_start=False)
    return agent

# Ensure web directory exists
web_dir = Path("web")
web_dir.mkdir(exist_ok=True)

# Regex to filter text in parentheses and handle resulting whitespace
PAREN_REGEX = re.compile(r"\s*\([^)]*\)\s*")

def filter_internal_notes(text: str) -> str:
    """Removes text in parentheses and cleans up lines."""
    lines = text.splitlines()
    filtered_lines = []
    for line in lines:
        filtered = PAREN_REGEX.sub(" ", line).strip()
        if filtered:
            filtered_lines.append(filtered)
    return "\n".join(filtered_lines)

class ChatRequest(BaseModel):
    message: str
    session_id: str

class NewSessionResponse(BaseModel):
    session_id: str
    stage_id: str
    stage_name: str
    message: str

@app.get("/", response_class=HTMLResponse)
async def get_index():
    index_path = web_dir / "index.html"
    if not index_path.exists():
        return "<h1>index.html not found in web/ directory</h1>"
    return index_path.read_text(encoding="utf-8")

@app.get("/api/stages")
async def get_stages():
    return [
        {
            "id": s.id,
            "name": s.name,
            "description": s.description,
            "has_requirements": s.requirements_file is not None
        }
        for s in config.stages
    ]

@app.post("/api/session/new")
async def create_session():
    session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
    try:
        async with agent_lock:
            a = get_agent()
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None,
                lambda: a.run_test_mode(session_id=session_id, response=None)
            )
        logger.info(f"New session created: {session_id}")
        return result
    except Exception as e:
        logger.exception(f"Error creating session {session_id}")
        return {"session_id": session_id, "stage_id": None, "stage_name": None, 
                "message": "", "status": "error", "completed_stages": [],
                "is_new_session": True, "error": str(e)}

@app.get("/api/state/{session_id}")
async def get_session_state(session_id: str):
    st_path = state_path_for_session(logs_dir=config.logs_dir, session_id=session_id)
    if not st_path.exists():
        raise HTTPException(status_code=404, detail="Session not found")
    
    state = load_state(logs_dir=config.logs_dir, session_id=session_id)
    return state.to_dict()

@app.post("/api/chat")
async def chat(request: ChatRequest):
    try:
        async with agent_lock:
            a = get_agent()
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None, 
                lambda: a.run_test_mode(session_id=request.session_id, response=request.message)
            )
        logger.info(f"Chat turn completed for session {request.session_id}: status={result.get('status')}")
        return result
    except Exception as e:
        logger.exception(f"Error in chat for session {request.session_id}")
        return {"session_id": request.session_id, "stage_id": None, "stage_name": None,
                "message": "", "status": "error", "completed_stages": [],
                "is_new_session": False, "error": str(e)}

@app.get("/api/stage/{stage_id}/questions")
async def get_stage_questions(stage_id: str):
    stage = next((s for s in config.stages if s.id == stage_id), None)
    if not stage:
        raise HTTPException(status_code=404, detail="Stage not found")
    
    text = stage.questions_file.read_text(encoding="utf-8")
    return {"text": filter_internal_notes(text)}

@app.get("/api/stage/{stage_id}/requirements")
async def get_stage_requirements(stage_id: str):
    stage = next((s for s in config.stages if s.id == stage_id), None)
    if not stage:
        raise HTTPException(status_code=404, detail="Stage not found")
    
    if not stage.requirements_file or not stage.requirements_file.exists():
        return {"text": "In dieser Stage werden nur Informationen erhoben."}
    
    text = stage.requirements_file.read_text(encoding="utf-8")
    return {"text": filter_internal_notes(text)}

@app.get("/api/session/export/{session_id}")
async def export_session(session_id: str):
    st_path = state_path_for_session(logs_dir=config.logs_dir, session_id=session_id)
    if not st_path.exists():
        raise HTTPException(status_code=404, detail="Session not found")
    
    return FileResponse(
        path=st_path, 
        filename=f"state_{session_id}.json",
        media_type="application/json"
    )

@app.post("/api/session/import")
async def import_session(file: UploadFile = File(...)):
    content = await file.read()
    try:
        data = json.loads(content.decode("utf-8"))
        # Basic validation
        if "current_stage_id" not in data or "current_conversation" not in data:
            raise ValueError("Invalid state file format")
        
        # Determine session_id from filename or generate new one
        original_filename = file.filename or ""
        match = re.search(r"state_(.*)\.json", original_filename)
        if match:
            session_id = match.group(1)
        else:
            session_id = "imported_" + datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save to logs_v2
        st_path = state_path_for_session(logs_dir=config.logs_dir, session_id=session_id)
        st_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        
        return {"session_id": session_id}
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Import failed: {str(e)}")

if __name__ == "__main__":
    # Start the server on port 6000 as requested
    uvicorn.run(app, host="0.0.0.0", port=8000)
