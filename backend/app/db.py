# import os
# from sqlalchemy import create_engine
# from sqlalchemy.ext.declarative import declarative_base
# from sqlalchemy.orm import sessionmaker
# from supabase import create_client, Client
# from dotenv import load_dotenv

# # Load biến môi trường từ file .env
# # from pathlib import Path
# # env_path = Path(__file__).parent.parent / '.env'
# # load_dotenv(dotenv_path=env_path)

# # from pathlib import Path
# # env_path = Path(__file__).resolve().parents[1] / ".env"
# # print("🔍 Loading .env from:", env_path)   # debug đường dẫn
# # load_dotenv(dotenv_path=env_path)

# from pathlib import Path
# env_path = Path('backend/.env').resolve().parents[1] / ".env"
# print("🔍 Loading .env from:", env_path)
# load_dotenv(dotenv_path=env_path)

# # ==== Supabase configuration ====

# SUPABASE_URL = os.getenv("SUPABASE_URL")
# SUPABASE_KEY = os.getenv("SUPABASE_KEY")
# DATABASE_URL = os.getenv("DATABASE_URL")

# # Kiểm tra biến môi trường
# if not SUPABASE_URL:
#     raise ValueError("❌ Missing SUPABASE_URL in .env")
# if not SUPABASE_KEY:
#     raise ValueError("❌ Missing SUPABASE_KEY in .env")
# if not DATABASE_URL:
#     raise ValueError("❌ Missing DATABASE_URL in .env")

# # ==== SQLAlchemy setup for direct DB access ====
# try:
#     engine = create_engine(DATABASE_URL)
#     SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
#     Base = declarative_base()
# except Exception as e:
#     raise RuntimeError(f"❌ Failed to connect to DATABASE_URL: {e}")

# # ==== Supabase client for REST API / Storage ====
# try:
#     supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
# except Exception as e:
#     raise RuntimeError(f"❌ Failed to create Supabase client: {e}")

# # Dependency cho FastAPI
# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# def get_supabase_client():
#     return supabase


# backend/app/db.py
import os
import asyncpg
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL not found in env")

_pool = None

async def get_pool():
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(DATABASE_URL, min_size=1, max_size=5)
    return _pool
