from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from .routers import portfolios
from .services.portfolio import (
    PortfolioNotFoundError,
    EmptyPortfolioUpdateError,
    NullPortfolioFieldError
)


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
# Exception Handlers
# -----------------------------

@app.exception_handler(PortfolioNotFoundError)
async def portfolio_not_found_handler(
    request: Request,
    exc: PortfolioNotFoundError
):
    return JSONResponse(
        status_code=status.HTTP_404_NOT_FOUND,
        content={"detail": "Portfolio not found"}
    )


@app.exception_handler(EmptyPortfolioUpdateError)
async def empty_portfolio_update_handler(
    request: Request,
    exc: EmptyPortfolioUpdateError
):
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "detail": "At least one field must be provided for update"
        }
    )


@app.exception_handler(NullPortfolioFieldError)
async def null_portfolio_field_handler(
    request: Request,
    exc: NullPortfolioFieldError
):
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
        content={"detail": f"{exc} cannot be null"}
    )


# -----------------------------
# General Endpoints
# -----------------------------

@app.get("/", tags=["General"])
def root():
    return {"message": "Welcome to FinSight API!"}


@app.get("/health", tags=["General"])
def health_check():
    return {"status": "healthy"}


# -----------------------------
# Register Routers
# -----------------------------

app.include_router(portfolios.router)