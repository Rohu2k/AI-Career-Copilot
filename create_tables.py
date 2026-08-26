from db import engine, Base
from models import User, Reports

Base.metadata.create_all(engine)

print("Tables created successfully!")