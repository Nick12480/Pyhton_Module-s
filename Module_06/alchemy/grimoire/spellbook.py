from .validator import validate_ingredients as vi


def record_spell(spell_name: str, ingredients: str) -> str:
    return (
        f'record_spell("{spell_name}", "{ingredients}")'
        f"Spell recorded: {spell_name} ({vi(ingredients)})"
    )
