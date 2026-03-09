def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(artifacts, key=lambda a: a['power'], reverse=True)


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda m: m['power'] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda s: "* " + s + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    return {
        'max_power': max(mages, key=lambda m: m['power'])['power'],
        'min_power': min(mages, key=lambda m: m['power'])['power'],
        'avg_power': round(sum(m['power'] for m in mages) / len(mages), 2)
    }


def main() -> None:
    artifacts = [
        {'name': 'Crystal Orb', 'power': 85, 'type': 'magic'},
        {'name': 'Fire Staff', 'power': 92, 'type': 'fire'},
        {'name': 'Iron Shield', 'power': 60, 'type': 'defense'},
    ]
    print("Testing artifact sorter...")
    sorted_artifacts = artifact_sorter(artifacts)
    for a in sorted_artifacts:
        print(f"{a['name']} ({a['power']} power)")

    mages = [
        {'name': 'Gandalf', 'power': 95, 'element': 'fire'},
        {'name': 'Merlin', 'power': 70, 'element': 'ice'},
        {'name': 'Saruman', 'power': 88, 'element': 'lightning'},
    ]
    print("\nTesting power filter (min 80)...")
    strong_mages = power_filter(mages, 80)
    for m in strong_mages:
        print(f"{m['name']} ({m['power']} power)")

    spells = ["fireball", "heal", "shield"]
    print("\nTesting spell transformer...")
    transformed = spell_transformer(spells)
    print(" ".join(transformed))

    print("\nTesting mage stats...")
    stats = mage_stats(mages)
    print(stats)


if __name__ == "__main__":
    main()
