import unicodedata


def normalize_name(name: str):

    name = name.lower()

    name = name.strip()


    name = unicodedata.normalize(
        "NFD",
        name
    )

    name = "".join(

        char for char in name

        if unicodedata.category(
            char
        ) != "Mn"

    )


    return name

PLAYER_ALIASES = {

    "messi":
    "Lionel_Messi",

    "lionel messi":
    "Lionel_Messi",

    "cristiano":
    "Cristiano_Ronaldo",

    "cristiano ronaldo":
    "Cristiano_Ronaldo",

    "mbappe":
    "Kylian_Mbappé",

    "kylian mbappe":
    "Kylian_Mbappé",

    "lamine yamal":
    "Lamine_Yamal"

}

def resolve_player_name(
        name:str
):

    normalized=normalize_name(
        name
    )


    return PLAYER_ALIASES.get(
        normalized,
        name.replace(
            " ",
            "_"
        )
    )