# backend/create_tables.py
from backend.database import engine, Base
from backend.models import Emails

# Create all tables
Base.metadata.create_all(bind=engine)
print("Tables created successfully!")