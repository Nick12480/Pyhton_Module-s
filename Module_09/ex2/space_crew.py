from enum import Enum
from typing import List
from datetime import datetime
from pydantic import BaseModel, Field, model_validator, ValidationError


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True


class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: List[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def validate_mission_safety(self):
        if not self.mission_id.startswith("M"):
            raise ValueError("Contact ID must start with 'M'")

        if not any(m.rank in [Rank.captain, Rank.commander]
                   for m in self.crew):
            raise ValueError(
                "Mission must have at least one Commander or Captain")
        if self.duration_days > 365:
            experienced_count = len(
                [m for m in self.crew if m.years_experience >= 5])
            if experienced_count < len(self.crew) / 2:
                raise ValueError(
                    "Long missions need 50% experienced crew (5+ years)")
        if not all(m.is_active for m in self.crew):
            raise ValueError("All crew members must be active")
        return self


def main():
    print("\nSpace Mission Crew Validation")
    print("=" * 41)

    try:
        # 1. Valide Mission erstellen
        crew_members = [
            CrewMember(
                member_id="MEM001",
                name="Sarah Connor",
                rank=Rank.commander,
                age=45,
                specialization="Mission Command",
                years_experience=20
            ),
            CrewMember(
                member_id="MEM002",
                name="John Smith",
                rank=Rank.lieutenant,
                age=32,
                specialization="Navigation",
                years_experience=8
            ),
            CrewMember(
                member_id="MEM003",
                name="Alice Johnson",
                rank=Rank.officer,
                age=28,
                specialization="Engineering",
                years_experience=6
            )
        ]

        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date="2024-10-01T10:00:00",
            duration_days=900,
            crew=crew_members,
            budget_millions=2500.0
        )

        print("Valid mission created:\n"
              f"Mission: {mission.mission_name}\n"
              f"ID: {mission.mission_id}\n"
              f"Destination: {mission.destination}\n"
              f"Duration: {mission.duration_days} days\n"
              f"Budget: ${mission.budget_millions}M\n"
              f"Crew size: {len(mission.crew)}\n"
              "Crew members:")
        for member in mission.crew:
            print(
                f"- {member.name} ({member.rank.value}) "
                f"- {member.specialization}"
                )

    except ValidationError as e:
        print(f"Unexpected error: {e}")
    print("\n")
    print("=" * 41)

    try:

        bad_crew = [
            CrewMember(
                member_id="MEM004",
                name="No Leader",
                rank=Rank.cadet,
                age=20,
                specialization="Cleaning",
                years_experience=1
            )
        ]

        SpaceMission(
            mission_id="M_FAIL",
            mission_name="Failed Mission",
            destination="Moon",
            launch_date=datetime.now(),
            duration_days=10,
            crew=bad_crew,
            budget_millions=100.0
        )
    except ValidationError as e:
        print("Expected validation error:")

        print(e.errors()[0]['msg'])


if __name__ == "__main__":
    main()
