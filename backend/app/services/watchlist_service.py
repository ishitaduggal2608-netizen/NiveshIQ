from sqlalchemy.orm import Session

from app.models.watchlist import Watchlist


def add_to_watchlist(db: Session, user_id, symbol: str):
    symbol = symbol.strip().upper()

    existing = db.query(Watchlist).filter(
        Watchlist.user_id == user_id,
        Watchlist.symbol == symbol
    ).first()

    if existing:
        return None

    watchlist_item = Watchlist(
        user_id=user_id,
        symbol=symbol
    )

    db.add(watchlist_item)
    db.commit()
    db.refresh(watchlist_item)

    return watchlist_item


def get_user_watchlist(db: Session, user_id):
    return db.query(Watchlist).filter(
        Watchlist.user_id == user_id
    ).order_by(Watchlist.created_at.desc()).all()


def remove_from_watchlist(db: Session, user_id, symbol: str):
    symbol = symbol.strip().upper()

    item = db.query(Watchlist).filter(
        Watchlist.user_id == user_id,
        Watchlist.symbol == symbol
    ).first()

    if not item:
        return False

    db.delete(item)
    db.commit()

    return True