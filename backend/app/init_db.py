from app.database.base import Base
from app.database.session import engine

# Import models so SQLAlchemy registers them
from app.models.user import User


def create_tables():
    Base.metadata.create_all(bind=engine)
    print("NiveshIQ database tables created successfully!")


if __name__ == "__main__":
    create_tables()