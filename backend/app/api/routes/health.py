from fastapi import APIRouter
from fastapi.responses import PlainTextResponse
from app.services import llm
from app.services.csv_import import SAMPLE_CSV, TEMPLATE_CSV

router = APIRouter()


@router.get("/health")
def health(): return {"ok": True, "llm": llm.available(), "model": llm.model()}


@router.get("/sample.csv", response_class=PlainTextResponse)
def sample(): return SAMPLE_CSV


@router.get("/template.csv", response_class=PlainTextResponse)
def template(): return TEMPLATE_CSV
