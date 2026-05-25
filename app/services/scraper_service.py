import requests
from bs4 import BeautifulSoup
from app.utils.text_utils import (
    resolve_player_name
)

def scrape_player(name: str):

    name=resolve_player_name(
    name
)

    url=f"https://en.wikipedia.org/wiki/{name}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers
    )

    if response.status_code != 200:
        return None

    soup = BeautifulSoup(
        response.text,
        "lxml"
    )

    title = soup.find("h1")

    if not title:
        return None

    player_name = title.text.strip()

    infobox = soup.find(
        "table",
        class_="infobox"
    )

    if not infobox:
        return None

    rows = infobox.find_all("tr")

    birth_date = "Unknown"
    nationality = "Unknown"
    position = "Unknown"
    teams = "Unknown"

    for row in rows:

        header = row.find("th")
        value = row.find("td")

        if not header or not value:
            continue

        label = header.get_text(
            strip=True
        )

        text = value.get_text(
            " ",
            strip=True
        )

        if "Full name" in label:

            player_name = text

        elif "Date of birth" in label:

            birth_date = text[:40]

        elif "Place of birth" in label:

            country = text.split(",")[-1].strip()

            nationality = country

        elif "Position" in label:

            position = text[:50]

        elif "Current team" in label:

            teams = text[:60]

    return {

        "name": player_name,

        "nationality": nationality,

        "birth_date": birth_date,

        "teams": teams,

        "position": position

    }