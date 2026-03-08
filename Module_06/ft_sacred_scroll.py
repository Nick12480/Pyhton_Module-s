import alchemy.elements


def main():
    print(
        "=== Sacred Scroll Mastery ==="
        "\n"
        "\n"
        "Testing direct module access:"
          )

    print(
        f"alchemy.elements.create_fire(): {alchemy.elements.create_fire()}\n"
        f"alchemy.elements.create_water(): {alchemy.elements.create_water()}\n"
        f"alchemy.elements.create_earth(): {alchemy.elements.create_earth()}\n"
        f"alchemy.elements.create_air(): {alchemy.elements.create_air()}\n"
        )

    print("Testing package-level access (controlled by __init__.py):")

    print(f"alchemy.create_fire(): {alchemy.create_fire()}")
    print(f"alchemy.create_water(): {alchemy.create_water()}")

    try:
        alchemy.create_earth()
    except AttributeError:
        print("alchemy.create_earth(): AttributeError - not exposed")

    try:
        alchemy.create_air()
    except AttributeError:
        print("alchemy.create_air(): AttributeError - not exposed")

    print(
        "\nPackage metadata:"
        f"\nVersion: {alchemy.__version__}\n"
        f"Autor: {alchemy.__author__}"
    )


if __name__ == "__main__":
    main()
