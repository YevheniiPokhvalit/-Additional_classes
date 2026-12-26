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
        self._hp += heal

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
        return (f"{self.name} [HP: {self._hp}/{self._max_hp} | Сила: {self.attack_power}]")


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

    def add_item(self, new_item):
        for item in self.inventory:
            if item["name"] == new_item["name"]:
                item["qty"] += new_item.get("qty", 1)
                return  
        self.inventory.append(new_item.copy())



    def use_item(self, item_name):
        for item in self.inventory:
            if item["name"] == item_name and item["qty"] > 0:
                if "heal" in item: 
                    self.heal(item["heal"])
                if "bonus_atk" in item:
                    self.attack_power += item["bonus_atk"]

                item["qty"] -= 1
                self.inventory = [i for i in self.inventory if i["qty"] > 0]
                return True
        print(f"Предмет: {item_name} відсутній!")
        return False

    def to_dict(self):
        return {
            "name" : self.name,
            "level" : self.level,
            "exp" : self.exp, 
            "hp" : self.hp,
            "max_hp" : self._max_hp,
            "attack_power" : self.attack_power,
            "gold" : self.__gold,
            "inventory" : self.inventory
        }


    @classmethod
    def from_dict(cls, data):
        hero = cls(
            name=data["name"], 
            max_hp=data["max_hp"],
            attack_power=data["attack_power"], 
            level=data["level"], 
            exp=data["exp"], 
            gold=data["gold"], 
            inventory=data.get("inventory", [])
            
        )
class Monster(Entity):
    def __init__(self, name, max_hp, attack_power, reward_gold, reward_exp, loot_drop=None):
        super().__init__(name, max_hp, attack_power)
        self.reward_gold = reward_gold
        self.reward_exp = reward_exp
        self.loot_drop = loot_drop


    def spacial_attack(self, target):
        if random.random() < 0.25:
            critical_damage = self.attack_power * 2
            print(f"Критичний  удар: {critical_damage} урону!")
            target.take_damage(critical_damage)
        else:
            self.attack(target)


def generate_monster(hero_level=1):
    scale = 1 + (hero_level-1) * 0.2
    monsters = [("Гоблін", 53, 34, 67, 45, {"name" : "Мале зілля здоров'я", "heal": 30, "qty": 2}) , ("Скелет", 43, 92, 18, 38, {"name" : "Мале зілля здоров'я", "heal": 30, "qty": 2}) , ("Троль", 47, 34, 67, 45, None) , ("Темний маг", 58, 47, 20, 75, {"name" : "Мале зілля здоров'я", "heal": 30, "qty": 2})]
    random.choice(monsters)


    name, attack, hp, exp, gold, loot = random.choice(monsters)
    return Monster(name = name, max_hp = hp*scale, attack_power = attack*scale, reward_gold = gold*scale, reward_exp = exp*scale, loot_drop = loot)

if __name__ == "__main__":
    hero = Hero("Vlad")
    monster = generate_monster(hero.level)
    print(hero)
    print(monster)

    
