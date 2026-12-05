import random

class Entity():
    def __init__(self, name, max_hp, attack_power):
        self.name = name
        self._max_hp = int(max_hp)
        self._hp = int(max_hp)
        self.attack_power = int(attack_power)


    def is_alive(self):
        return self._hp > 0    


    def take_damage(self, amount):
        damage = max(0, int(amount))
        self._hp -= damage

        if self._hp < 0:
            self._hp = 0
        print(f"Отримана шкода: {damage} | Поточне здоров'я: {self._hp}")



    def heal(self, amount):
        heal = int(amount)
        self._hp =+ heal

        if self._hp > self._max_hp:
            print(f"Було відновлено: {self._hp} HP")

    def attack(self, target):
        self.target = target
        max_DM = int(self.attack_power * 1.2)
        min_DM = int(self.attack_power * 0.8)

        DM = random.randint(min_DM, max_DM)
        print(f"{self.name} завдає шкоди по {target.name}")

        target.take_damage(DM)

    def __str__(self):
        print(f"{self.name} [HP: {self._hp}/{self.max_hp} | Сила: {self.attack_power}]")


class Hero(Entity):
    def __init__(self, name, max_hp=100, attack_power=15, level=1, exp=0, gold=50, inventory=None):
        super().__init__(name, max_hp, attack_power)
        self.level = int(level)
        self.exp = int(exp)
        self.__gold = gold
        self.inventory = inventory if inventory is None else [{"name": "Мале зілля здоров'я", "heal": 30, "qty": 2}]


    def get_gold(self):
        return self.__gold

    def add_gold(self, amount):
        if amount > 0:
            self.__gold += amount
            print(f"Отримано: {amount} GOLD | Новий баланс: {self.__gold}")

    def spend_gold(self, amount):
        if 0 < amount and amount <= self.__gold:
            self._gold -= amount
            return True
        print(f"Попередження! Недостатньо коштів!")
        return False

    def gain_exp(self, amount):
        self.exp += amount
        print(f"Отримано досвіду {amount} | Загальна к-сть досвіду: {self.exp}")

        while self.exp >= self.level * 100:
            self.exp -= self.level * 100
            self.level += 1
            self._max_hp += 20
            self._hp = self._max_hp
            self.attack_power += 4
            print(f"Левел: {self.level} | Максимальне HP: {self._max_hp} HP | Сила: {self.attack_power}")


