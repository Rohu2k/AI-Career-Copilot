from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Default to SQLite for local development
DATABASE_URL = os.environ.get(
    "DATABASE_URL", 
    "sqlite:///project.db"
)

if DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False}
    )
else:
    engine = create_engine(
        DATABASE_URL,
        pool_pre_ping = True,
        connect_args = {
            "ssl" :{
                "ssl":True
            }
        }
    )
Sessionlocal = sessionmaker(bind=engine)

Base = declarative_base()









