import time
from functools import wraps


def spell_timer(func: callable) -> callable:
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Casting...")
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Spell took {end - start:.4f} seconds")
        return result
    return wrapper


def power_validator(min_power: int) -> callable:
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            if args[1] < min_power:
                return "Insufficient power for this spell"
            return func(*args, **kwargs)
        return wrapper
    return decorator


def retry_spell(max_attempts: int) -> callable:
    def decorator(func: callable) -> callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"Attempt {attempt} failed: {e}")
            return "Spell failed after all attempts"
        return wrapper
    return decorator


class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool:
        return len(name) >= 3 and name.replace(" ", "").isalpha()

    @power_validator(min_power=10)
    def cast_spell(self, power: int, spell_name: str) -> str:
        return f"{spell_name} cast with {power} power!"


@spell_timer
def fireball(target: str) -> str:
    return f"Fireball hits {target}!"


def main() -> None:
    print("=== Testing spell timer ===")
    print(fireball("Dragon"))

    print("\n=== Testing power validator & MageGuild ===")
    guild = MageGuild()
    print(guild.cast_spell(15, "Fireball"))
    print(guild.cast_spell(5, "Fireball"))

    print("\n=== Testing validate mage name ===")
    print(MageGuild.validate_mage_name("Gandalf"))
    print(MageGuild.validate_mage_name("X2"))
    print(MageGuild.validate_mage_name("Al"))

    print("\n=== Testing retry spell ===")

    @retry_spell(max_attempts=3)
    def unstable_spell():
        raise ValueError("Spell unstable!")

    print(unstable_spell())


if __name__ == "__main__":
    main()
