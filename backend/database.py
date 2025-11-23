"""Database configuration and session management"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import DB_HOST, DB_PORT, DB_NAME, DB_USER, DB_PASSWORD

# Database URL
DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Create engine
engine = create_engine(DATABASE_URL, echo=False)

# Create session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()


def get_db_session():
    """Create and return a database session"""
    session = SessionLocal()
    try:
        return session
    except Exception as e:
        session.close()
        raise Exception(f"Error creating database session: {e}")


def init_db():
    """Initialize database tables"""
    Base.metadata.create_all(bind=engine)

