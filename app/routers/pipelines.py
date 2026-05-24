
from fastapi import APIRouter, Form
from app.controllers.pipeline_controller import parse_pipeline as _parse_pipeline

router = APIRouter(prefix="/pipelines", tags=["Pipelines"])


@router.post("/parse")
def parse_pipeline(
    nodes: str = Form(...),
    edges: str = Form(...),
):
    
    return _parse_pipeline(nodes, edges)
