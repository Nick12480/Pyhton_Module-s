from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(default=None, max_length=200)


def main():
    print("\nSpace Station Data Validation")
    print("=" * 40)
    try:
        station = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2024-05-10T06:09:00"
        )
        print("Valid station created:")
        print(
            f"ID: {station.station_id}\n"
            f"Name: {station.name}\n"
            f"Crew: {station.crew_size}\n"
            f"Power: {station.power_level}\n"
            f"Oxygen: {station.oxygen_level}\n"
            f"Status: {station.is_operational}\n"
            f"Last maintenance: {station.last_maintenance}\n"
            f"Notes: {station.notes}"
        )
    except ValidationError as e:
        print(f"Unexpected error: {e}")

    print("=" * 40)

    try:
        bad_station = SpaceStation(  # noqa: F841
            station_id="BAD",
            name="Broken Station",
            crew_size=50,
            power_level=110,
            oxygen_level=90,
            last_maintenance="2024-05-10T12:00:00"
        )
        print(
            f"ID: {bad_station.station_id}\n"
            f"Name: {bad_station.name}\n"
            f"Crew: {bad_station.crew_size}\n"
            f"Power: {bad_station.power_level}\n"
            f"Oxygen: {bad_station.oxygen_level}\n"
            f"Status: {bad_station.is_operational}\n"
            f"Last maintenance: {bad_station.last_maintenance}\n"
            f"Notes: {bad_station.notes}"
        )
    except ValidationError as e:
        print("\nExpected validation error:")
        print(e)


if __name__ == "__main__":
    main()
