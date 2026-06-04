from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:password@db:5432/cartdb"
engine = create_engine(DATABASE_URL)
session = sessionmaker(autocommit=False, autoflush=False , bind=engine)

import time

for i in range(10):
    try:
        engine.connect()
        break
    except:
        time.sleep(2)