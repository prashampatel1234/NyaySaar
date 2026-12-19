from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from app.config.settings import settings

database_url = settings.DATABASE_URL
if database_url.startswith("postgres://"):
    database_url = database_url.replace("postgres://", "postgresql+psycopg2://", 1)
elif database_url.startswith("postgresql://"):
    database_url = database_url.replace("postgresql://", "postgresql+psycopg2://", 1)

database_engine = create_engine(
    database_url,
    pool_pre_ping=True
)

DatabaseSession = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=database_engine
)

Base = declarative_base()


def get_database_session():
    db_session = DatabaseSession()
    try:
        yield db_session
    finally:
        db_session.close()