from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..schemas.portfolio import (
    PortfolioCreate,
    PortfolioUpdate,
    PortfolioResponse
)
from ..services import portfolio as portfolio_service


router = APIRouter(
    prefix="/portfolios",
    tags=["Portfolios"]
)


@router.post(
    "",
    response_model=PortfolioResponse,
    status_code=status.HTTP_201_CREATED
)
def create_portfolio(
    portfolio: PortfolioCreate,
    db: Session = Depends(get_db)
):
    return portfolio_service.create_portfolio(
        db,
        portfolio
    )


@router.get(
    "",
    response_model=list[PortfolioResponse]
)
def get_portfolios(
    db: Session = Depends(get_db)
):
    return portfolio_service.get_portfolios(db)


@router.get(
    "/{portfolio_id}",
    response_model=PortfolioResponse
)
def get_portfolio(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    return portfolio_service.get_portfolio(
        db,
        portfolio_id
    )


@router.put(
    "/{portfolio_id}",
    response_model=PortfolioResponse,
    status_code=status.HTTP_200_OK
)
def replace_portfolio(
    portfolio_id: int,
    portfolio_data: PortfolioCreate,
    db: Session = Depends(get_db)
):
    return portfolio_service.replace_portfolio(
        db,
        portfolio_id,
        portfolio_data
    )


@router.patch(
    "/{portfolio_id}",
    response_model=PortfolioResponse,
    status_code=status.HTTP_200_OK
)
def update_portfolio(
    portfolio_id: int,
    updated_data: PortfolioUpdate,
    db: Session = Depends(get_db)
):
    return portfolio_service.update_portfolio(
        db,
        portfolio_id,
        updated_data
    )


@router.delete(
    "/{portfolio_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_portfolio(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    return portfolio_service.delete_portfolio(
        db,
        portfolio_id
    )