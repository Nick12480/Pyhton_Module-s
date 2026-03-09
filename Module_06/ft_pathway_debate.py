from alchemy.transmutation.basic import lead_to_gold, stone_to_gem
from alchemy.transmutation.advanced import philosophers_stone, elixir_of_life
import alchemy.transmutation.advanced


def main():
    print(
        "=== Pathway Debate Mastery ===\n"
        "\nTesting Absolute Imports (from basic.py):\n"
        f"lead_to_gold(): {lead_to_gold()}\n"
        f"stone_to_gem(): {stone_to_gem()}\n"
    )

    print(
        "\nTesting Relative Imports (from advanced.py):\n"
        f"philosophers_stone(): {philosophers_stone()}"
        f"\nelixir_of_life(): {elixir_of_life()}"
    )

    print(
        "\nTesting Package Access:\n"
        "alchemy.transmutation.lead_to_gold(): "
        f"{alchemy.transmutation.lead_to_gold()}\n"
        "alchemy.transmutation.philosophers_stone():"
        f"{alchemy.transmutation.elixir_of_life()}"
    )

    print("\nBoth pathways work! Absolute: clear, Relative: concise")


if __name__ == "__main__":
    main()
