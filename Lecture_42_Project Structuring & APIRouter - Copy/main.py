from fastapi import FastAPI
from core.config import settings

app = FastAPI(settings={"title": settings.app_name, "version": "1.0.0"})