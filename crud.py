from sqlmodel import Session, select
from models import City
from db import engine

def get_all_cities():
    with Session(engine) as session:
        return session.exec(select(City)).all()

def get_city_by_id(city_id: int):
    with Session(engine) as session:
        return session.get(City, city_id)

def create_city(city: City):
    with Session(engine) as session:
        session.add(city)
        session.commit()
        session.refresh(city)
        return city

def update_city(city_id: int, city_data: City):
    with Session(engine) as session:
        city = session.get(City, city_id)
        if not city:
            return None
        for key, value in city_data.dict(exclude_unset=True).items():
            setattr(city, key, value)
        session.add(city)
        session.commit()
        session.refresh(city)
        return city

def delete_city(city_id: int):
    with Session(engine) as session:
        city = session.get(City, city_id)
        if not city:
            return None
        session.delete(city)
        session.commit()
        return city
