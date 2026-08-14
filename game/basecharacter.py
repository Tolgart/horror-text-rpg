import random
from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, name: str, hp: int, damage: int, defense: int):
        self._name = name
        self._hp = hp
        self._damage = damage
        self._defense = defense

    def is_alive(self) -> bool:
        return self._hp > 0

    def take_damage(self, damage: int) -> int:
        defense = random.randint(1, self._defense) if self._defense > 0 else 0
        blocked = defense // 2
        actual_damage = max(0, damage - blocked)
        self._hp = max(self._hp - actual_damage, 0)
        return actual_damage

    def __str__(self) -> str:
        return f"{self._name} | HP: {self._hp} | DMG: {self._damage} | DEF: {self._defense}"