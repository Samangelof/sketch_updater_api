# app/main.py
from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI
from app.routes import update
import os

app = FastAPI(title="Updater API")
app.include_router(update.router)

static_dir = os.path.join(os.path.dirname(__file__), "static")
app.mount("/static", StaticFiles(directory=static_dir), name="static")

app.include_router(update.router)