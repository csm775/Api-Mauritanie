from sqlmodel import SQLModel, Field

class City(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name_fr: str
    name_ar: str
    region: str
    population: int = None
    description_fr: str = None
    photo_url: str = None
    latitude: float = None
    longitude: float = None
