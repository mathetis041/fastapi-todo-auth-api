from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# --- DATABASE URL ---
SQLALCHEMY_DATABASE_URL = "sqlite:///./fastapi.db" 
# For Postgres, it would be:
# SQLALCHEMY_DATABASE_URL = "postgresql+asyncpg://user:password@localhost/dbname"

# --- ENGINE ---
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}  # only for SQLite
)

# --- SESSION ---
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# --- BASE CLASS FOR MODELS ---
Base = declarative_base()

# --- DEPENDENCY ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
