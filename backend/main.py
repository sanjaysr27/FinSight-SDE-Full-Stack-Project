from fastapi import FastAPI, HTTPException, status, Depends
from pydantic import BaseModel, Field, ConfigDict, field_validator
from sqlalchemy.orm import Session
from sqlalchemy import select

from .database import get_db
from .models import Portfolio


app = FastAPI(
    title="FinSight API",
    description="Backend API for the FinSight portfolio analytics platform",
    version="0.3.0",
    openapi_tags=[
        {
            "name": "General",
            "description": "General API and health-check endpoints"
        },
        {
            "name": "Portfolios",
            "description": "Portfolio creation and management"
        }
    ]
)

# -----------------------------
# Pydantic Models
# -----------------------------

class PortfolioCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)

    @field_validator("name", mode="before")
    @classmethod
    def validate_name(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value


class PortfolioUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    description: str | None = Field(
        default=None,
        max_length=500
    )

    @field_validator("name", mode="before")
    @classmethod
    def validate_name(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value


class PortfolioResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None = None

# -----------------------------
# API Endpoints
# -----------------------------

@app.get("/", tags=["General"])
def root():
    return {"message": "Welcome to FinSight API!"}


@app.get("/health", tags=["General"])
def health_check():
    return {"status": "healthy"}


@app.post(
    "/portfolios",
    response_model=PortfolioResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["Portfolios"]
)
def create_portfolio(
    portfolio: PortfolioCreate,
    db: Session = Depends(get_db)
):
    new_portfolio = Portfolio(
        name=portfolio.name,
        description=portfolio.description
    )

    db.add(new_portfolio)
    db.commit()
    db.refresh(new_portfolio)

    return new_portfolio


@app.get(
    "/portfolios",
    response_model=list[PortfolioResponse],
    tags=["Portfolios"]
)
def get_portfolios(db: Session = Depends(get_db)):
    portfolios = db.scalars(select(Portfolio)).all()
    return portfolios


@app.get(
    "/portfolios/{portfolio_id}",
    response_model=PortfolioResponse,
    tags=["Portfolios"]
)
def get_portfolio(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    portfolio = db.get(Portfolio, portfolio_id)

    if portfolio is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio not found"
        )

    return portfolio


@app.put(
    "/portfolios/{portfolio_id}",
    response_model=PortfolioResponse,
    status_code=status.HTTP_200_OK,
    tags=["Portfolios"]
)
def replace_portfolio(
    portfolio_id: int,
    portfolio_data: PortfolioCreate,
    db: Session = Depends(get_db)
):
    portfolio = db.get(Portfolio, portfolio_id)

    if portfolio is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio not found"
        )

    portfolio.name = portfolio_data.name
    portfolio.description = portfolio_data.description

    db.commit()
    db.refresh(portfolio)

    return portfolio

@app.patch(
    "/portfolios/{portfolio_id}",
    response_model=PortfolioResponse,
    status_code=status.HTTP_200_OK,
    tags=["Portfolios"]
)
def update_portfolio(
    portfolio_id: int,
    updated_data: PortfolioUpdate,
    db: Session = Depends(get_db)
):
    portfolio = db.get(Portfolio, portfolio_id)

    if portfolio is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio not found"
        )

    changes = updated_data.model_dump(exclude_unset=True)

    if not changes:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="At least one field must be provided for update"
        )

    for field, value in changes.items():
        if value is None:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
                detail=f"{field} cannot be null"
            )

        setattr(portfolio, field, value)

    db.commit()
    db.refresh(portfolio)

    return portfolio

@app.delete(
    "/portfolios/{portfolio_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Portfolios"]
)
def delete_portfolio(
    portfolio_id: int,
    db: Session = Depends(get_db)
):
    portfolio = db.get(Portfolio, portfolio_id)

    if portfolio is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio not found"
        )

    db.delete(portfolio)
    db.commit()

    return None