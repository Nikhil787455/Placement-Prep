from dotenv import load_dotenv
import os
from pathlib import Path
load_dotenv(Path(__file__).resolve().parents[1] / '.env')

DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./careercraft.db')
SECRET_KEY = os.getenv('SECRET_KEY', 'super-secret-key')
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', '180'))
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY', '')
FRONTEND_URL = os.getenv('FRONTEND_URL', 'http://localhost:3000')
