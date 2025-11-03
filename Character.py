class Character:
    def __init__(self, name, age=25, skill="basic", health=None, attack=10, is_alive=True, max_health=100):
        self.name = name
        self.age = age
        self.skill = skill
        self.health = health if health is not None else max_health
        self.attack = attack
        self.is_alive = is_alive
        self.max_health = max_health

    def take_damage(self, damage):
        if not self.is_alive:
            return
        self.health -= damage
        if self.health <= 0:
            self.health = 0
            self.is_alive = False
            print(f"{self.name} has been defeated.")
        else:
            print(f"{self.name} has received {damage} damage. Health is {self.health}/{self.max_health}")

    def attack_target(self, target):
        if not self.is_alive:
            print(f"{self.name} is dead and can't attack.")
            return
        damage = self.attack
        print(f"{self.name} attacks {target.name} for {damage} damage")
        target.take_damage(damage)

    def heal(self, amount):
        if not self.is_alive:
            return
        if self.health < self.max_health:
            self.health = min(self.max_health, self.health + amount)
            print(f"{self.name} heals for {amount}. Health {self.health} / {self.max_health}")
            
    def move(self, dx, dy, level):
        new_x, new_y = self.x + dx, self.y + dy
        if not (0 <= new_x < level.width and 0 <= new_y < level.height):
            print("Ouch! Wall collision—can't go there.")
            return  

        cell = level.grid[new_y][new_x]
        if cell == '#': 
            print("Blocked by wall!")
            return
        elif cell in [e.name[0] for e in level.enemies if e.is_alive]:
            print("An enemy blocks your path! Attack first?")
            return 
        elif cell in ['P', 'S']:
            print("You found an item!")

        level.grid[self.y][self.x] = '.'
        self.x, self.y = new_x, new_y
        level.grid[new_y][new_x] = 'H'  
        print(f"{self.name} moves to ({self.x}, {self.y}).")

class Player(Character):
    def __init__(self, name):
        super().__init__(name, age=30, skill="heroic", is_alive=True, health=150, attack=15)
        self.inventory = []
        self.x = 0
        self.y = 0
    
    def move(self, dx, dy, level):
        new_x, new_y = self.x + dx, self.y + dy
        if not (0 <= new_x < level.width and 0 <= new_y < level.height):
            print("Ouch! Wall collision—can't go there.")
            return
        cell = level.grid[new_y][new_x]
        if cell == '#':  
            print("Blocked by wall!")
            return
        level.grid[self.y][self.x] = '.'  # Clear old
        self.x, self.y = new_x, new_y
        level.grid[self.y][self.x] = 'H'  # Mark new pos
        print(f"{self.name} moves to ({self.x}, {self.y}).")
    
    def add_item(self, item):
        self.inventory.append(item)
        print(f"{self.name} picks up {item}.")

class Enemy(Character):
    def __init__(self, name, age, health, attack):
        super().__init__(name, age=0, skill='feral', is_alive=True, max_health=health, health=health, attack=attack)