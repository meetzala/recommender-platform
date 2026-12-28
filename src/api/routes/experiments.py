"""GET /experiments — A/B experiment management."""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List, Dict, Any
from datetime import datetime

from src.ab_testing.experiment import experiment_service

router = APIRouter()


class ExperimentCreate(BaseModel):
    name: str
    description: Optional[str] = None
    variants: List[str]  # e.g., ["control", "treatment"]
    traffic_split: Optional[List[float]] = None  # e.g., [0.5, 0.5]
    start_date: Optional[str] = None
    end_date: Optional[str] = None


class ExperimentResponse(BaseModel):
    id: str
    name: str
    status: str
    variants: List[str]
    traffic_split: List[float]
    created_at: str


@router.get("/experiments", response_model=List[ExperimentResponse])
async def list_experiments():
    """List all A/B experiments."""
    return experiment_service.list_experiments()


@router.post("/experiments", response_model=ExperimentResponse)
async def create_experiment(request: ExperimentCreate):
    """Create a new A/B experiment."""
    try:
        return experiment_service.create_experiment(
            name=request.name,
            description=request.description,
            variants=request.variants,
            traffic_split=request.traffic_split,
            start_date=request.start_date,
            end_date=request.end_date,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/experiments/{exp_id}/results")
async def get_experiment_results(exp_id: str):
    """Get A/B experiment results with statistical significance."""
    try:
        return experiment_service.get_results(exp_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.post("/experiments/{exp_id}/rollback")
async def rollback_experiment(exp_id: str):
    """Rollback an experiment (route all traffic to control)."""
    try:
        return experiment_service.rollback(exp_id)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))