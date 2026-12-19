from contextlib import asynccontextmanager

from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.settings import settings
from app.config.database import Base, database_engine

from app.models.user import User

from app.api.auth import auth_router
from app.api.upload import router as upload_router
from app.api.chat import router as chat_router
from app.api.summary import router as summary_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=database_engine)
    print("Database tables created.")
    print("Server started")
    yield
    print("Server stopped")


app = FastAPI(
    title="NyaySaar API",
    description="AI powered legal assistant",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth_router)
app.include_router(upload_router, prefix="/api", tags=["Upload"])
app.include_router(chat_router, prefix="/api", tags=["Chat"])
app.include_router(summary_router, prefix="/api", tags=["Summary"])

@app.get("/")
def root():
    return {
        "message": "NyaySaar API running",
        "environment": settings.APP_ENV
    }

