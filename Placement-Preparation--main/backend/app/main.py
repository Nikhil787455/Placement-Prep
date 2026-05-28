from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import auth, chat, code, dsa, history, interview, jobs, labs, library, resume, user
from app.core.database import init_db

app = FastAPI(
    title='CareerCraft API',
    description='Placement preparation platform API',
    version='1.0.0'
)


@app.on_event('startup')
def on_startup():
    init_db()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[],
    allow_origin_regex=r'http://(localhost|127\.0\.0\.1):[0-9]+',
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*']
)

app.include_router(dsa.router, prefix='/api')
app.include_router(chat.router, prefix='/api')
app.include_router(code.router, prefix='/api')
app.include_router(labs.router, prefix='/api')
app.include_router(library.router, prefix='/api')
app.include_router(resume.router, prefix='/api')
app.include_router(interview.router, prefix='/api')
app.include_router(auth.router, prefix='/api')
app.include_router(user.router, prefix='/api')
app.include_router(jobs.router, prefix='/api')
app.include_router(history.router, prefix='/api')


@app.get('/')
def read_root():
    return {'message': 'CareerCraft API is running!'}


@app.get('/health')
def health_check():
    return {'status': 'ok'}
