import os
from sqlmodel import SQLModel, create_engine
from dotenv import load_dotenv

load_dotenv()

# For SQLite
# sqlite_file_name = "database.db"
# sqlite_url = f"sqlite:///{sqlite_file_name}"
# engine = create_engine(sqlite_url, echo=True)


DATABSE_URL = os.getenv("DATABASE_URL")

engine = create_engine(DATABSE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
