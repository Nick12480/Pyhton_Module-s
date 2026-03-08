from ex0.Card import Card
from ex2.Magical import Magical
from ex2.Combatable import Combatable


class EliteCard(Card, Combatable, Magical):
    def __init__(self, name, cost, rarity, attack, mana):
        super().__init__(name, cost, rarity)
        self.attack_power = attack
        self.mana = mana

    def play(self, game_state: dict) -> dict:
        return {
            "card_played": self.name,
            "mana_used": self.mana,
            'effect': 'Elite card deployed with combat and magic abilities'
        }

    def attack(self, target) -> dict:
        return {
             "attacker": self.name,
             "target": target,
             "damage": self.attack_power,
             "combat_type": "melee"
        }

    def defend(self, incoming_damage: int) -> dict:
        return {
            "defender": self.name,
            "damage_taken": incoming_damage,
            "damage_blocked": self.attack_power - incoming_damage,
            "still_alive": True
        }

    def get_combat_stats(self) -> dict:
        return {
            "name": self.name,
            "attack_power": self.attack_power,
            "combat_type": "melee"
        }

    def cast_spell(self, spell_name: str, targets: list) -> dict:
        return {
            "caster": self.name,
            "spell": spell_name,
            "targets": targets,
            "mana_used": self.cost
        }

    def channel_mana(self, amount):
        return {
            "channeled": amount,
            "total_mana": self.mana + amount
        }

    def get_magic_stats(self) -> dict:
        return {
            "name": self.name,
            "mana": self.mana,
            "spell_power": 67
        }
