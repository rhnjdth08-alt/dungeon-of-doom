import json
from player import Player
from world import Room
from combat import Enemy
from combat import  run_combat
from items import health_potion, mana_potion, strength_scroll, iron_sword, shield, Shop

# Create rooms
start = Room("Start Room", "A dark cold place where your journey begins.")
forest = Room("Forest", "Tall trees surround you. It's quiet... too quiet.")
forest.items.append(health_potion)
forest.items.append(iron_sword)
merchant = Room("Merchant's Shop", "A cozy shop with various items for sale.")
merchant.shop = Shop()
cave = Room("Cave", "A damp cave with strange noises.")
cave.items.append(shield)
river = Room("River", "A flowing river blocks part of your path.")
river.items.append(mana_potion)
bridge = Room("Bridge", "An old wooden bridge.")
bridge.items.append(strength_scroll)
village = Room("Village", "An abandoned village.")
dungeon = Room("Dungeon", "A scary underground dungeon.")
dungeon.items.append(health_potion)
dungeon.items.append(mana_potion)
throne = Room("Throne Room", "The final room... something powerful is here.")

# Connect rooms
start.add_exit("north", forest)
start.add_exit("west", merchant)

merchant.add_exit("east", start)

forest.add_exit("south", start)
forest.add_exit("east", cave)

cave.add_exit("west", forest)
cave.add_exit("north", river)

river.add_exit("south", cave)
river.add_exit("east", bridge)

bridge.add_exit("west", river)
bridge.add_exit("north", village)

village.add_exit("south", bridge)
village.add_exit("east", dungeon)

dungeon.add_exit("west", village)
dungeon.add_exit("north", throne)

throne.add_exit("south", dungeon)

rooms = {
    "start": start,
    "forest": forest,
    "merchant": merchant,
    "cave": cave,
    "river": river,
    "bridge": bridge,
    "village": village,
    "dungeon": dungeon,
    "throne": throne
}

# Create player
player = Player("Hero")
player.add_item(health_potion)
player.add_item(health_potion)
current_room = start

#  Create enemies
goblin = Enemy("Goblin", 30, 5, 10)
orc = Enemy("Orc", 40, 8, 15)
skeleton = Enemy("Skeleton", 35, 6, 12)
boss = Enemy("Dragon King", 60, 15, 50)

#  Assign enemies to rooms
forest.enemy = goblin
cave.enemy = orc
dungeon.enemy = skeleton
throne.enemy = boss

def save_game(player, current_room):
    data = {
        "name": player.name,
        "hp": player.hp,
        "gold": player.gold,
        "current_room": current_room.name,
        "inventory": [item.name for item in player.inventory]
    }
    with open("save.json", "w") as f:
        json.dump(data, f)

        print("Game saved!")

def load_game(player, rooms):
    try:
        with open("save.json", "r") as f:
            data = json.load(f)

            player.name = data["name"]
            player.hp = data["hp"]
            player.gold = data["gold"]
            current_room_name = data["current_room"]
            current_room = rooms.get(current_room_name)

        print("Game loaded!")
        return current_room
    
    except:
        print("No save file found!")
        return None
    
def enter_shop(shop, player, room):
    """Handle shop interaction loop"""
    while True:
        shop.display_shop()
        choice = input("Which item? (number or 'exit' to leave): ").strip()
        if choice.lower() == "exit":
            print("You leave the shop.")
            break
        else:
            shop.buy_item(choice, player)

print("GAME LOOP STARTED")
current_room.describe()

while True:
    #  combat comes FIRST
    if current_room.enemy and current_room.enemy.is_alive():
        from combat import run_combat
        result = run_combat(player, current_room.enemy)

        if result == "lost":
            print("Game Over!")
            break
        elif result == "won":

            player.gold += current_room.enemy.gold_reward
            print(f"You defeated the {current_room.enemy.name} and earned {current_room.enemy.gold_reward} gold!")
            if current_room.enemy.name == "Dragon King":
                print("\nCongratulations!")
                print("You defeated the Dragon King and completed Dungeon of Doom!")
                break
            current_room.enemy = None

    command = input("\n> ").lower().strip()

    if command == "save":
        save_game(player, current_room)
    
    elif command == "load":
        loaded_room = load_game(player, rooms)
        if loaded_room:
            current_room = loaded_room
            current_room.describe()

    elif command == "quit":
        print("Goodbye!")
        break

    elif command.startswith("go "):
        parts = command.split()

        if len(parts) < 2:
            print("Go where?")
            continue

        direction = parts[1]

        if direction in current_room.exits:
            current_room = current_room.exits[direction]
            current_room.describe()
            # Automatically open shop if room has one
            if current_room.shop:
                enter_shop(current_room.shop, player, current_room)
        else:
            print("You can't go that way!")

    elif command == "help":
        print("Commands: go north/south/east/west, look, stats, pickup, shop, quit")

    elif command == "look":
        current_room.describe()

    elif command == "stats":
        player.show_stats()

    elif command == "pickup":
        if current_room.items:
            item = current_room.items.pop(0)
            player.add_item(item)
        else:
            print("No items to pick up here!")

    elif command == "shop":
        if current_room.shop:
            enter_shop(current_room.shop, player, current_room)
        else:
            print("There's no shop here!")

    else:
        print("Unknown command.")