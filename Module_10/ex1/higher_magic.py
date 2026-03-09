def spell_combiner(spell1: callable, spell2: callable) -> callable:
    def combined(*args):
        return (spell1(*args), spell2(*args))
    return combined


def power_amplifier(base_spell: callable, multiplier: int) -> callable:
    def amplified(*args):
        return base_spell(*args) * multiplier
    return amplified


def conditional_caster(condition: callable, spell: callable) -> callable:
    def caster(*args):
        if condition(*args):
            return spell(*args)
        return "Spell fizzled"
    return caster


def spell_sequence(spells: list[callable]) -> callable:
    def sequence(*args):
        return [spell(*args) for spell in spells]
    return sequence


def main() -> None:
    combined = spell_combiner(
        lambda target: f"Fireball hits {target}",
        lambda target: f"Heals {target}"
    )
    print(combined("Dragon"))

    mega = power_amplifier(lambda power: power, 3)
    print(f"Original: 10, Amplified: {mega(10)}")

    caster = conditional_caster(
        lambda power: power >= 50,
        lambda power: f"Spell cast with {power} power!"
    )
    print(caster(80))
    print(caster(20))

    sequence = spell_sequence([
        lambda target: f"Fireball hits {target}",
        lambda target: f"Ice hits {target}",
        lambda target: f"Thunder hits {target}"
    ])
    print(sequence("Dragon"))


if __name__ == "__main__":
    main()
