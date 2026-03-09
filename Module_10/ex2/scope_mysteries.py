def mage_counter() -> callable:
    count = 0

    def counter():
        nonlocal count
        count += 1
        return count
    return counter


def spell_accumulator(initial_power: int) -> callable:
    total = initial_power

    def accumulate(amount: int) -> int:
        nonlocal total
        total += amount
        return total
    return accumulate


def enchantment_factory(enchantment_type: str) -> callable:
    def enchant(item: str) -> str:
        return f"{enchantment_type} {item}"
    return enchant


def memory_vault() -> dict[str, callable]:
    memories = {}

    def store(key: str, value) -> None:
        memories[key] = value
        return memories[key]

    def recall(key: str):
        return memories.get(key, "Memory not found")
    return {'store': store, 'recall': recall}


def main() -> None:
    print("=== Testing mage counter ===")
    counter = mage_counter()
    print(f"Call 1: {counter()}")
    print(f"Call 2: {counter()}")
    print(f"Call 3: {counter()}")

    print("\n=== Testing spell accumulator ===")
    accumulator = spell_accumulator(100)
    print(f"After +50: {accumulator(50)}")
    print(f"After +30: {accumulator(30)}")
    print(f"After +20: {accumulator(20)}")

    print("\n=== Testing enchantment factory ===")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Shield"))

    print("\n=== Testing memory vault ===")
    vault = memory_vault()
    vault['store']('spell', 'Fireball')
    vault['store']('mage', 'Gandalf')
    print(f"Recall spell: {vault['recall']('spell')}")
    print(f"Recall mage: {vault['recall']('mage')}")
    print(f"Recall unknown: {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
