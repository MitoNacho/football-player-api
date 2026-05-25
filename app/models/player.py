from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from app.database.session import Base


class Player(Base):

    __tablename__="players"

    id=Column(
        Integer,
        primary_key=True,
        index=True
    )

    name=Column(
        String,
        unique=True
    )

    nationality=Column(
        String
    )

    birth_date=Column(
        String
    )

    teams=Column(
        String
    )

    position=Column(
        String
    )