"""paulbarmettler.ch — FastAPI: /api/contact + statischer Astro dist/-Mount."""
from __future__ import annotations

import logging
import os
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, EmailStr, Field

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("paulbarmettler")

BASE_DIR = Path(__file__).resolve().parent.parent
DIST_DIR = BASE_DIR / "site" / "dist"

app = FastAPI(title="paulbarmettler.ch", docs_url=None, redoc_url=None)


class ContactMessage(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    email: EmailStr
    message: str = Field(min_length=1, max_length=5000)


@app.post("/api/contact")
async def contact(payload: ContactMessage) -> dict[str, bool]:
    logger.info(
        "Kontakt-Nachricht: name=%r email=%r message_len=%d",
        payload.name, payload.email, len(payload.message),
    )
    return {"ok": True}


@app.get("/api/health")
async def health() -> dict[str, bool]:
    return {"ok": True}


class _SPAStaticFiles(StaticFiles):
    """StaticFiles mit 404-Fallback auf dist/404.html (falls vorhanden)."""

    async def get_response(self, path: str, scope):  # type: ignore[override]
        response = await super().get_response(path, scope)
        if response.status_code == 404:
            fallback = DIST_DIR / "404.html"
            if fallback.is_file():
                return FileResponse(fallback, status_code=404)
        return response


if DIST_DIR.is_dir():
    app.mount("/", _SPAStaticFiles(directory=str(DIST_DIR), html=True), name="site")
else:
    @app.get("/")
    async def _missing_build() -> JSONResponse:
        return JSONResponse(
            {"ok": False, "error": "site/dist fehlt — 'npm run build' in site/ ausfuehren."},
            status_code=503,
        )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))
