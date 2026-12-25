from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, ConfigDict


app = FastAPI(
    title="FinSight API",
    description="Backend API for the FinSight portfolio analytics platform",
    version="0.2.0",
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


class PortfolioUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)


class PortfolioResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None = None


# -----------------------------
# Temporary In-Memory Storage
# -----------------------------

portfolios: dict[int, dict] = {}
next_portfolio_id = 1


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
def create_portfolio(portfolio: PortfolioCreate):
    global next_portfolio_id

    new_portfolio = {
        "id": next_portfolio_id,
        "name": portfolio.name,
        "description": portfolio.description
    }

    portfolios[next_portfolio_id] = new_portfolio
    next_portfolio_id += 1

    return new_portfolio


@app.get(
    "/portfolios",
    response_model=list[PortfolioResponse],
    tags=["Portfolios"]
)
def get_portfolios():
    return list(portfolios.values())


@app.get(
    "/portfolios/{portfolio_id}",
    response_model=PortfolioResponse,
    tags=["Portfolios"]
)
def get_portfolio(portfolio_id: int):
    portfolio = portfolios.get(portfolio_id)

    if portfolio is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio not found"
        )

    return portfolio


@app.put(
    "/portfolios/{portfolio_id}",
    response_model=PortfolioResponse,
    tags=["Portfolios"]
)
def update_portfolio(portfolio_id: int, updated_data: PortfolioUpdate):
    portfolio = portfolios.get(portfolio_id)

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
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                detail=f"{field} cannot be null"
            )

        portfolio[field] = value

    return portfolio


@app.delete(
    "/portfolios/{portfolio_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Portfolios"]
)
def delete_portfolio(portfolio_id: int):
    if portfolio_id not in portfolios:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Portfolio not found"
        )

    del portfolios[portfolio_id]
    return None
