from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class WeatherObservation(BaseModel):
    location_id: int = Field(gt=0)
    observed_at: datetime
    
    temperature: float | None = None
    humidity: float | None = Field(default=None, ge=0, le=100)
    pressure: float | None = Field(default=None, ge=0)
    wind_speed: float | None = Field(default=None, ge=0)
    rainfall: float | None = Field(default=None, ge=0)
    uv_index: float | None = Field(default=None, ge=0)
    weather_condition: str | None = None


class WeatherObservationResponse(WeatherObservation):
    id: int

    model_config = ConfigDict(from_attributes=True)