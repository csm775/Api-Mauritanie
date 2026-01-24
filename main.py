from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from crud import get_all_cities, get_city_by_id, create_city, update_city, delete_city
from seed import seed_data
from models import City
from db import init_db

import os

app = FastAPI(
    title="API Mauritanie - Villes",
    description="API pour présenter les villes de Mauritanie avec nom en arabe, photo et coordonnées",
    version="1.0"
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))


app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")), name="static")

iste
images_dir = os.path.join(BASE_DIR, "images")
if os.path.isdir(images_dir):
    app.mount("/images", StaticFiles(directory=images_dir), name="images")



@app.on_event("startup")
def on_startup():
    init_db()
    seed_data()


rontend
@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse(os.path.join(BASE_DIR, "static", "index.html"))



@app.get("/cities", tags=["Villes"])
def read_cities():
    cities = get_all_cities()
    return [city.dict() for city in cities]


@app.get("/cities/{city_id}", tags=["Villes"])
def read_city(city_id: int):
    city = get_city_by_id(city_id)
    if not city:
        raise HTTPException(status_code=404, detail="Ville non trouvée")
    return city.dict()


@app.post("/cities", tags=["Villes"])
def add_city(city: City):
    new_city = create_city(city)
    return new_city.dict()


@app.put("/cities/{city_id}", tags=["Villes"])
def edit_city(city_id: int, city: City):
    updated_city = update_city(city_id, city)
    if not updated_city:
        raise HTTPException(status_code=404, detail="Ville non trouvée")
    return updated_city.dict()


@app.delete("/cities/{city_id}", tags=["Villes"])
def remove_city(city_id: int):
    deleted_city = delete_city(city_id)
    if not deleted_city:
        raise HTTPException(status_code=404, detail="Ville non trouvée")
    return {"message": f"Ville {city_id} supprimée avec succès"}


if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
