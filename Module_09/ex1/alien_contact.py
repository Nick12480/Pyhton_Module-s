from enum import Enum
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, Field, model_validator, ValidationError


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def check_business_rules(self):
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")

        if self.contact_type == ContactType.physical and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")

        if self.contact_type == ContactType.telepathic \
                and self.witness_count < 3:
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses")

        if self.signal_strength > 7.0 and not self.message_received:
            raise ValueError(
                "Strong signals (> 7.0) should include received messages")

        return self


def main():
    print("Alien Contact Log Validation")
    print("=" * 38)

    valid_contact = AlienContact(
        contact_id="AC_2024_001",
        timestamp=datetime(2024, 7, 4, 3, 15, 0),
        location="Area 51, Nevada",
        contact_type=ContactType.radio,
        signal_strength=8.5,
        duration_minutes=45,
        witness_count=5,
        message_received="Greetings from Zeta Reticuli",
    )

    print("Valid contact report:"
          f"  ID:        {valid_contact.contact_id}\n"
          f"  Type:      {valid_contact.contact_type}\n"
          f"  Location:  {valid_contact.location}\n"
          f"  Signal:    {valid_contact.signal_strength}/10\n"
          f"  Duration:  {valid_contact.duration_minutes} minutes\n"
          f"  Witnesses: {valid_contact.witness_count}\n"
          f"  Message:   '{valid_contact.message_received}'\n")
    print("=" * 38)

    try:
        AlienContact(
            contact_id="AC_2024_002",
            timestamp=datetime(2024, 7, 4, 3, 15, 0),
            location="Roswell, New Mexico",
            contact_type=ContactType.telepathic,
            signal_strength=3.0,
            duration_minutes=10,
            witness_count=1,
        )
    except ValidationError as e:
        print("Expected validation error:\n"
              f"{e.errors()[0]['msg'].replace('Value error, ', '')}")


if __name__ == "__main__":
    main()
