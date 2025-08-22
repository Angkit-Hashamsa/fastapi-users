from sqlalchemy import create_engine,String, Integer, Column, BOOLEAN
from sqlalchemy.orm import declarative_base,relationship,sessionmaker




DATA_BASE_URL = 'postgresql+psycopg2://postgres:password@localhost:5432/Social_media'

engine = create_engine(DATA_BASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db=sessionLocal()

    try:
        yield db
    finally:
        db.close()