from Character import Enemy, Player
class Level:
    def __init__(self, name, description, width=5, height=5):
        self.name = name
        self.description = description
        self.width = width
        self.height = height
        self.grid = [['.' for _ in range(self.width)] for _ in range(self.height)]
        self.enemies = []
        self.items = []
        self.exits = {}
    
    def add_enemy(self, enemy):
        self.enemies.append(enemy)
    
    def add_item(self, item):
        self.items.append(item)
    
    def add_exit(self, direction, next_level):
        self.exits[direction] = next_level

    def place_at(self, entity, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = entity.name[0].upper()
            if isinstance(entity, Enemy):
                self.enemies.append(entity)
                entity.x, entity.y = x, y
            print(f"Placed {entity.name} at ({x}, {y}).")
        else:
            print(f"Invalid position ({x}, {y}) for {self.name}.")
        

    def display(self):
        print(f"\n--- {self.name} ---")
        print(self.description)
        if self.items:
            print(f"Items here: {', '.join(self.items)}")
        if self.enemies and any(e.is_alive for e in self.enemies):
            print(f"Enemies: {', '.join(e.name for e in self.enemies if e.is_alive)}")
        if self.exits:
            print(f"Exits: {', '.join(self.exits.keys())}")
        print("\nGrid Map")
        for row in self.grid:
            print(" ".join(row))
    
    def remove_item(self, item_name):
        if item_name in self.items:
            self.items.remove(item_name)
            return item_name
        return None