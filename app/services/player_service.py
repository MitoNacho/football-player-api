from sqlalchemy.orm import Session

from app.models.player import Player
from app.services.scraper_service import scrape_player


def get_or_create_player(
        name:str,
        db:Session
):


    player=(
        db.query(Player)
        .filter(
            Player.name==name
        )
        .first()
    )


    if player:

        return player


    scraped_data=scrape_player(name)


    if not scraped_data:

        return None


    existing_player=(

        db.query(Player)

        .filter(
            Player.name==
            scraped_data["name"]
        )

        .first()

    )


    if existing_player:

        return existing_player


    new_player=Player(

        name=scraped_data["name"],
        nationality=scraped_data["nationality"],
        birth_date=scraped_data["birth_date"],
        teams=scraped_data["teams"],
        position=scraped_data["position"]

    )


    db.add(new_player)

    db.commit()

    db.refresh(new_player)


    return new_player