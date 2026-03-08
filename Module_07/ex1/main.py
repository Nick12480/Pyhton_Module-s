from ex0.CreatureCard import CreatureCard
from ex1.Deck import Deck
from ex1.SpellCard import SpellCard
from ex1.ArtifactCard import ArtifactCard


def main():
    print("=== DataDeck Deck Builder ===")
    print("Building deck with different card types...")

    deck = Deck()
    deck.add_card(CreatureCard("Fire Dragon", 5, "Legendary", 7, 5))
    deck.add_card(SpellCard("Lightning Bolt", 3, "Rare", "damage"))
    deck.add_card(ArtifactCard("Mana Crystal", 2,
                               "Common", 5, "+1 mana per turn"))

    print(deck.get_deck_stats())
    print("\nDrawing and playing cards:\n")
    while len(deck.cards) > 0:
        card = deck.draw_card()

        if isinstance(card, CreatureCard):
            card_type = "Creature"
        elif isinstance(card, SpellCard):
            card_type = "Spell"
        elif isinstance(card, ArtifactCard):
            card_type = "Artifact"

        print(f"Drew: {card.name} ({card_type})")
        print("Play result:", card.play({}))
        print()
    print(
        "\nPolymorphism in action: Same interface, different card behaviors!"
        )


if __name__ == "__main__":
    main()
