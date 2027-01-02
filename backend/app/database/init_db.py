
from app.database.base import Base
from app.database.session import engine

# Import all models so SQLAlchemy registers their tables.
from app.models.user import User
from app.models.watchlist import Watchlist
from app.models.portfolio import Portfolio
from app.models.transaction import Transaction
from app.models.holding import Holding
from app.models.security_scan import SecurityScan


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("NiveshIQ database tables created successfully!")


if __name__ == "__main__":
    create_tables()
