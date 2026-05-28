from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.code_runner import safe_run_code

router = APIRouter(prefix='/code', tags=['code'])

class CodeRunRequest(BaseModel):
    language: str
    code: str
    stdin: str = ''

class CodeRunResponse(BaseModel):
    stdout: str
    stderr: str
    exit_code: int

@router.post('/run', response_model=CodeRunResponse)
def run_code(request: CodeRunRequest):
    stdout, stderr, exit_code = safe_run_code(request.language, request.code, request.stdin)
    if exit_code != 0 and not stdout:
        raise HTTPException(status_code=400, detail=stderr or 'Execution failed')
    return {'stdout': stdout, 'stderr': stderr, 'exit_code': exit_code}
