from sqlmodel import SQLModel, create_engine

DATABASE_URL = "sqlite:///mauritanie.db"
engine = create_engine(DATABASE_URL, echo=True)

def init_db():
    from models import City
    SQLModel.metadata.create_all(engine)
