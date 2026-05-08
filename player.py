class Player:
    def __init__(self, name):
        self.name = name
        self.hp = 100
        self.max_hp = 100
        self.attack = 14
        self.defence = 5
        self.gold = 25
        self.inventory = []

    def add_item(self, item):
        if len(self.inventory) < 10:
            self.inventory.append(item)
            print(f"{item.name} added to inventory.")
        else:
            print("Inventory full! Cannot add item.")

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0

    def heal(self, amount):
        self.hp += amount
        if self.hp > self.max_hp:
            self.hp = self.max_hp

    def is_alive(self):
        return self.hp > 0
    
    def show_stats(self):
        print(f"{self.name}|HP:{self.hp}/{self.max_hp}|Gold:{self.gold}")

                   
               


