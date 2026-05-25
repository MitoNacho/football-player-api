from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.player import Player
from app.schemas.player_schema import PlayerCreate, PlayerResponse
from app.services.scraper_service import scrape_player
from app.services.player_service import (
    get_or_create_player
)
from fastapi import HTTPException

router = APIRouter(
    tags=["Players"]
)


@router.post("/players")
def create_player(
        player:PlayerCreate,
        db:Session=Depends(get_db)
):


    new_player=Player(

        name=player.name,
        nationality=player.nationality,
        birth_date=player.birth_date,
        teams=player.teams,
        position=player.position
    )


    db.add(new_player)

    db.commit()

    db.refresh(new_player)


    return new_player


@router.get(
    "/players/{name}",
    response_model=PlayerResponse
)

def get_player(
    name:str,
    db:Session=Depends(get_db)
):


    player=get_or_create_player(
        name,
        db
    )


    if not player:

        raise HTTPException(

            status_code=404,
            detail="Jugador no encontrado"

        )


    return player