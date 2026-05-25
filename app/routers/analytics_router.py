from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db

from app.services.analytics_service import (
    get_ticket_summary_service,
    get_category_distribution_service
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)


@router.get("/summary")
def get_summary(
    db: Session = Depends(get_db)
):

    return get_ticket_summary_service(db)


@router.get("/categories")
def get_category_distribution(
    db: Session = Depends(get_db)
):

    return get_category_distribution_service(db)