from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.session import get_db
from app.models.user import User
from app.schemas.watchlist import WatchlistCreate, WatchlistResponse
from app.services.watchlist_service import (
    add_to_watchlist,
    get_user_watchlist,
    remove_from_watchlist
)


router = APIRouter(
    prefix="/api/v1/watchlist",
    tags=["Watchlist"]
)


@router.post(
    "/",
    response_model=WatchlistResponse,
    status_code=status.HTTP_201_CREATED
)
def add_stock(
    watchlist_data: WatchlistCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    item = add_to_watchlist(
        db,
        current_user.id,
        watchlist_data.symbol
    )

    if item is None:
        raise HTTPException(
            status_code=409,
            detail="This stock is already in your watchlist."
        )

    return item


@router.get(
    "/",
    response_model=list[WatchlistResponse]
)
def view_watchlist(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_user_watchlist(db, current_user.id)


@router.delete("/{symbol}")
def delete_stock(
    symbol: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    deleted = remove_from_watchlist(
        db,
        current_user.id,
        symbol
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Stock not found in your watchlist."
        )

    return {"message": f"{symbol.upper()} removed from watchlist."}