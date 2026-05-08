import random
import player


class Enemy:
    def __init__(self, name, hp, attack, gold_reward):
        self.name = name
        self.hp = hp
        self.max_hp = hp
        self.attack = attack
        self.gold_reward = gold_reward

    def take_damage(self, amount):
        self.hp -= amount
        if self.hp < 0:
            self.hp = 0

    def is_alive(self):
        return self.hp > 0

    @staticmethod
    def create_enemies():
        return {
            "goblin": Enemy("Goblin", 30, 5, 10),
            "orc": Enemy("Orc", 40, 8, 15),
            "skeleton": Enemy("Skeleton", 35, 6, 12),
            "troll": Enemy("Troll", 50, 10, 20),
        }


#  OUTSIDE the class
def run_combat(player, enemy):
    print(f"\n Combat starts! {player.name} vs {enemy.name}")

    turn_count = 0
    while player.is_alive() and enemy.is_alive():
        turn_count += 1
        print(f"\n{player.name} HP: {player.hp}")
        print(f"{enemy.name} HP: {enemy.hp}")

        action = input("Choose: [A]ttack / [R]un / [U]se item: ").lower().strip()

        if action == "a":
            damage = player.attack + random.randint(-2, 2)
            enemy.take_damage(damage)
            print(f"You hit the {enemy.name} for {damage} damage!")

        elif action == "u":
            if player.inventory:
                print("\nInventory:")
                for i, item in enumerate(player.inventory):
                    print(f"{i+1}. {item.name}")

                try:
                    choice = int(input("Choose item number: ")) - 1

                    if 0 <= choice < len(player.inventory):
                        item = player.inventory.pop(choice)

                        if item.item_type == "consumable":
                            player.hp += item.value
                            print(f"You used {item.name} and healed {item.value} HP!")
                    else:
                        print("Invalid choice!")

                except:
                    print("Invalid input!")

            else:
                print("No items in inventory!")

        elif action == "r":
            print("You run away!")
            return "ran"

        else:
            print("Invalid action! Try again.")

        # Enemy attacks back
        if enemy.name == "Dragon King" and turn_count % 3 == 0:
            damage = enemy.attack * 2 
            player.take_damage(damage)
            print("Dragon King uses Fire Breath!")
            print(f"You take {damage} massive damage!")
        else:
            damage = enemy.attack + random.randint(-2, 2)
            player.take_damage(damage)
            print(f"The {enemy.name} hit you for {damage} damage!")

    if not player.is_alive():
        return "lost"
    elif not enemy.is_alive():
        return "won"