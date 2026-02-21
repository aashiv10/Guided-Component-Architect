from typing import Dict, Optional

# Simple in-memory store (good enough for evaluation)
_SESSIONS: Dict[str, str] = {}

def get_last_code(session_id: str) -> Optional[str]:
    return _SESSIONS.get(session_id)

def set_last_code(session_id: str, code: str) -> None:
    _SESSIONS[session_id] = code