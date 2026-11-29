from decimal import Decimal

from sqlalchemy.dialects.postgresql import insert

from typing import cast

from sqlalchemy import Table

from app.database import engine
from app.model import Locations


SEED_LOCATIONS = [
    {
        "city": "Dayton",
        "state": "Ohio",
        "country": "US",
        "latitude": Decimal("39.76"),
        "longitude": Decimal("-84.19"),
        "timezone": "America/New_York",
    },
    {
        "city": "Columbus",
        "state": "Ohio",
        "country": "US",
        "latitude": Decimal("39.96"),
        "longitude": Decimal("-83.00"),
        "timezone": "America/New_York",
    },
    {
        "city": "Cincinnati",
        "state": "Ohio",
        "country": "US",
        "latitude": Decimal("39.10"),
        "longitude": Decimal("-84.51"),
        "timezone": "America/New_York",
    },
]


def main() -> None:
    locations = cast(Table, Locations.__table__)

    statement = (
        insert(locations)
        .values(SEED_LOCATIONS)
        .on_conflict_do_nothing(index_elements=[locations.c.city])
        .returning(locations.c.city)
    )

    with engine.begin() as connection:
        inserted_cities = connection.execute(statement).scalars().all()

    print(f"Inserted {len(inserted_cities)} location(s).")


if __name__ == "__main__":
    main()