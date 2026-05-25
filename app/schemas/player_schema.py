from pydantic import BaseModel
from pydantic import ConfigDict


class PlayerCreate(BaseModel):

    name: str
    nationality: str
    birth_date: str
    teams: str
    position: str


class PlayerResponse(PlayerCreate):

    id: int

    model_config = ConfigDict(
        from_attributes=True
    )