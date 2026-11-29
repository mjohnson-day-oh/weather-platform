from fastapi import Depends, FastAPI
from pydantic import ConfigDict
from sqlalchemy.orm import Session

from common.schemas.weather import WeatherObservation

from .database import get_db
from .model import WeatherObservations


app = FastAPI()


class ObservationResponse(WeatherObservation):
    id: int

    model_config = ConfigDict(from_attributes=True)


@app.post("/weather-observations", response_model=ObservationResponse)
def create_observation(
    item: WeatherObservation,
    db: Session = Depends(get_db),
):
    db_item = WeatherObservations(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item