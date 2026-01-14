# app/routes/update.py
from fastapi import APIRouter, Depends, Header, HTTPException
from fastapi.responses import FileResponse
from loguru import logger
from app.config import settings
import json
import os


router = APIRouter(prefix="/api/v1/update", tags=["update"])

@router.get("/")
async def get_update(x_api_token: str = Header(None)):
    if x_api_token != settings.API_TOKEN:
        logger.debug(f"Forbidden access attempt with token: {x_api_token}")
        logger.debug(f"Expected token: {settings.API_TOKEN}")
        raise HTTPException(status_code=403, detail="Forbidden")
    path = os.path.join(settings.STATIC_DIR, "update.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)








# import hashlib, os, json
# from datetime import date

# def register_new_build(path, app_name, version, changelog):
#     sha256 = hashlib.sha256(open(path, "rb").read()).hexdigest()
#     size = os.path.getsize(path)
#     meta = {
#         "app_name": app_name,
#         "latest_version": version,
#         "changelog": changelog,
#         "release_date": str(date.today()),
#         "download_url": f"https://updates.domain.com/builds/{os.path.basename(path)}",
#         "sha256": sha256,
#         "size_bytes": size
#     }
#     with open("update.json", "w", encoding="utf-8") as f:
#         json.dump(meta, f, ensure_ascii=False, indent=2)