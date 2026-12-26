from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models import Portfolio
from ..schemas.portfolio import PortfolioCreate, PortfolioUpdate


class PortfolioNotFoundError(Exception):
    pass


class EmptyPortfolioUpdateError(Exception):
    pass


class NullPortfolioFieldError(Exception):
    pass


def create_portfolio(
    db: Session,
    portfolio_data: PortfolioCreate
) -> Portfolio:

    new_portfolio = Portfolio(
        name=portfolio_data.name,
        description=portfolio_data.description
    )

    db.add(new_portfolio)
    db.commit()
    db.refresh(new_portfolio)

    return new_portfolio


def get_portfolios(db: Session):

    return db.scalars(select(Portfolio)).all()


def get_portfolio(
    db: Session,
    portfolio_id: int
) -> Portfolio:

    portfolio = db.get(Portfolio, portfolio_id)

    if portfolio is None:
        raise PortfolioNotFoundError()

    return portfolio


def replace_portfolio(
    db: Session,
    portfolio_id: int,
    portfolio_data: PortfolioCreate
) -> Portfolio:

    portfolio = get_portfolio(db, portfolio_id)

    portfolio.name = portfolio_data.name
    portfolio.description = portfolio_data.description

    db.commit()
    db.refresh(portfolio)

    return portfolio


def update_portfolio(
    db: Session,
    portfolio_id: int,
    updated_data: PortfolioUpdate
) -> Portfolio:

    portfolio = get_portfolio(db, portfolio_id)

    changes = updated_data.model_dump(exclude_unset=True)

    if not changes:
        raise EmptyPortfolioUpdateError()

    for field, value in changes.items():
        if value is None:
            raise NullPortfolioFieldError(field)

    for field, value in changes.items():
        setattr(portfolio, field, value)

    db.commit()
    db.refresh(portfolio)

    return portfolio


def delete_portfolio(
    db: Session,
    portfolio_id: int
) -> None:

    portfolio = get_portfolio(db, portfolio_id)

    db.delete(portfolio)
    db.commit()