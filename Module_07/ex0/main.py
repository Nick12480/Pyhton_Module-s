from ex0.CreatureCard import CreatureCard


def main():
    print("=== DataDeck Card Foundation ===")
    print("Testing Abstract Base Class Design:")

    # Karte erstellen
    dragon = CreatureCard("Fire Dragon", 5, "Legendary", 7, 5)

    # get_card_info() testen
    print("CreatureCard Info:")
    print(dragon.get_card_info())

    # is_playable() mit genug Mana
    print("\nPlaying Fire Dragon with 6 mana available:")
    print("Playable:", dragon.is_playable(6))

    # play() testen
    print("Play result:", dragon.play({}))

    # attack_target() testen
    print("\nFire Dragon attacks Goblin Warrior:")
    print("Attack result:", dragon.attack_target("Goblin Warrior"))

    # is_playable() mit zu wenig Mana
    print("\nTesting insufficient mana (3 available):")
    print("Playable:", dragon.is_playable(3))
    print("\nAbstract pattern successfully demonstrated!")


if __name__ == "__main__":
    main()
