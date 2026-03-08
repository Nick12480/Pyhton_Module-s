import alchemy.grimoire.spellbook
import alchemy.grimoire.validator


def main():
    print("=== Circular Curse Breaking ===")

    validate_ingredients = alchemy.grimoire.validator.validate_ingredients
    record_spell = alchemy.grimoire.spellbook.record_spell

    print("\nTesting ingredient validation:")
    result1 = validate_ingredients("fire air")
    print(f'validate_ingredients("fire air"): {result1}')

    result2 = validate_ingredients("dragon scales")
    print(f'validate_ingredients("dragon scales"): {result2}')

    print("\nTesting spell recording with validation:")
    result3 = record_spell("Fireball", "fire air")
    print(f'{result3}')

    result4 = record_spell("Dark Magic", "shadow")
    print(f'{result4}')

    print("\nTesting late import technique:")

    def cast_spell_late(spell_name: str, ingredients: str) -> str:

        import alchemy.grimoire.spellbook as sb
        return sb.record_spell(spell_name, ingredients)

    result5 = cast_spell_late("Lightning", "air")
    print(f'{result5}')

    print("\nCircular dependency curse avoided using late imports!")
    print("All spells processed safely!")


if __name__ == "__main__":
    main()
