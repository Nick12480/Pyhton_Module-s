from functools import reduce
from operator import add, mul
from functools import partial
from functools import lru_cache
from functools import singledispatch


@lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 1:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_reducer(spells: list[int], operation: str) -> int:
    operations = {
        'add': add,
        'multiply': mul,
        'max': lambda a, b: a if a > b else b,
        'min': lambda a, b: a if a < b else b
    }
    return reduce(operations[operation], spells)


def partial_enchanter(base_enchantment: callable) -> dict[str, callable]:
    return {
        'fire_enchant': partial(base_enchantment, power=50, element='fire'),
        'ice_enchant': partial(base_enchantment, power=50, element='ice'),
        'lightning_enchant': partial(base_enchantment,
                                     power=50, element='lightning')
    }


def base_enchantment(power: int, element: str, target: str) -> str:
    return f"{element} enchantment ({power} power) on {target}"


def spell_dispatcher() -> callable:
    @singledispatch
    def cast(spell):
        return f"Unknown spell type: {spell}"

    @cast.register(int)
    def _(spell):
        return f"Damage spell: {spell} damage!"

    @cast.register(str)
    def _(spell):
        return f"Enchantment: {spell}!"

    @cast.register(list)
    def _(spell):
        return f"Multi-cast: {', '.join(str(s) for s in spell)}!"

    return cast


def main():
    print("=== Testing memoized fibonacci ===")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("\n=== Testing spell reducer ===")
    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print(f"Min: {spell_reducer(spells, 'min')}")

    print("\n=== Testing partial enchanter ===")
    enchants = partial_enchanter(base_enchantment)
    print(enchants['fire_enchant'](target='Sword'))
    print(enchants['ice_enchant'](target='Shield'))
    print(enchants['lightning_enchant'](target='Staff'))

    print("\n=== Testing spell dispatcher ===")
    cast = spell_dispatcher()
    print(cast(42))
    print(cast("Fireball"))
    print(cast(["ice", "fire", "thunder"]))


if __name__ == "__main__":
    main()
