import random
from game.basecharacter import BaseCharacter

class Player(BaseCharacter):
    def __init__(self, name: str, hp: int, mental: int, damage: int, defense: int):
        super().__init__(name, hp, damage, defense)
        self._mental: int = mental
        self._inventory: list[str] = []

    def __str__(self) -> str:
        return f" Игрок: {self._name} | HP: {self._hp} | Ментальное здоровье: {self._mental} | Урон: {self._damage} | Защита: {self._defense}"

    def attack(self, enemy: Player) -> None:
        '''
        Используется для атаки на другого игрока или сущность.
        Урон = случайное значение от 1 до self.damage.
        '''
        damage = random.randint(1, self._damage) if self._damage > 0 else 0
        actual_damage = enemy.take_damage(damage)
        if enemy.is_alive():
            print(f"{enemy._name} получил {actual_damage} урона. Осталось {enemy._hp} здоровья.")
        else:
            print(f"{self._name} победил!")


