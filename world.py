class Room:
    def __init__(self, name, description):
        self.name = name
        self.description = description
        self.exits = {} #dictionary for directions
        self.items = []
        self.enemy = None
        self.shop = None

    def add_exit(self, direction, room):
        self.exits[direction] = room

    def describe(self):
        print("\n" + "="* 40)
        print(f"{self.name}")
        print("-"* 40)
        print(self.description)
        print("\nExits:", ",".join(self.exits.keys()))
        if self.items:
            print("\nItems here:")
            for item in self.items:
                print(f" - {item.name}")
        if self.shop:
            print("\n[Shop available - type 'shop' to enter]")
        if self.enemy and self.enemy.is_alive():
            print(f"\nEnemy here: {self.enemy.name}")
            
        print("=" * 40)
       