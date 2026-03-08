import alchemy
from alchemy.elements import create_water
from alchemy.potions import healing_potion as heal
from alchemy.potions import wisdom_potion
from alchemy.elements import create_earth, create_air


def main():

    print(
        "=== Import Transmutation Mastery ===\n"
        "\nMethod 1 - Full module import:\n"
        f"alchemy.elements.create_fire(): {alchemy.elements.create_fire()}\n"
    )

    print(
        "\nMethod 2 - Specific function import:\n"
        f"create_water(): {alchemy.create_water()}"
    )

    print(
        "\nMethod 3 - Aliased import:\n"
        f"heal(): {heal()}"
    )

    print(
        "\nMethod 4 - Multiple imports:\n"
        f"create_earth(): {create_earth()}\n"
        f"create_air(): {create_air()}\n"
        f"create_fire(): {alchemy.elements.create_fire()}\n"
        f"create_water(): {create_water()}\n"
        f"wisdom_potion(): {wisdom_potion()}"
    )

    print("\nAll import transmutation methods mastered!")


if __name__ == "__main__":
    main()
