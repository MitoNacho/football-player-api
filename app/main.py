from fastapi import FastAPI

from app.database.session import engine
from app.database.session import Base

from app.models.player import Player
from app.routers.players import router


Base.metadata.create_all(
    bind=engine
)


app = FastAPI(

    title="Football Player API",

    description="""
API desarrollada con FastAPI que obtiene información de jugadores
de fútbol mediante scraping de Wikipedia y almacenamiento local.

Funciones:

- búsqueda inteligente
- scraping automático
- persistencia SQLite
- normalización de nombres
- aliases
- documentación automática
""",

    version="1.0.0",

    contact={
        "name":"Nacho Naves"
    }

)

# MUY IMPORTANTE
app.include_router(router)


@app.get("/")
def home():

    return {
        "message":"Football API funcionando"
    }