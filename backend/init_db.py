from .database import Base, engine
from . import models

# Create all tables defined in our SQLAlchemy models
Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")