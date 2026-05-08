class Item:
    def __init__(self, name, item_type, value):
        self.name = name
        self.item_type = item_type
        self.value = value


# Create items
health_potion = Item("Health Potion", "consumable", 30)
mana_potion = Item("Mana Potion", "consumable", 20)
strength_scroll = Item("Strength Scroll", "buff", 5)
iron_sword = Item("Iron Sword", "weapon", 15)
shield = Item("Shield", "armor", 10)


class Shop:
    def __init__(self):
        self.items = [
            {"name": "Health Potion", "price": 20, "item": Item("Health Potion", "consumable", 30)},
            {"name": "Mana Potion", "price": 15, "item": Item("Mana Potion", "consumable", 20)},
            {"name": "Strength Scroll", "price": 50, "item": Item("Strength Scroll", "buff", 5)},
        ]
    
    def display_shop(self):
        print("\n" + "="*40)
        print("WELCOME TO THE SHOP")
        print("="*40)
        for i, item in enumerate(self.items, 1):
            print(f"{i}. {item['name']} - {item['price']} gold")
        print("="*40)
    
    def buy_item(self, choice, player):
        try:
            choice = int(choice) - 1
            if 0 <= choice < len(self.items):
                shop_item = self.items[choice]
                if player.gold >= shop_item['price']:
                    player.gold -= shop_item['price']
                    player.add_item(shop_item['item'])
                    print(f"You bought {shop_item['name']} for {shop_item['price']} gold!")
                else:
                    print(f"Not enough gold! Need {shop_item['price']}, you have {player.gold}.")
            else:
                print("Invalid choice!")
        except:
            print("Invalid input!")
