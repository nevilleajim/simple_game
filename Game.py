from Character import Character, Player, Enemy
from Levels import Level

class Game:
    def __init__(self):
        self.player = Player("Hero")
        self.current_level = self.create_starting_level()
        self.game_over = False

    def create_starting_level(self):
        treasure_room = self.create_final_level()
        level1 = Level("Forest Entrance", "You stand at the edge of a dark forest. A goblin lurks nearby.", 5, 5)
        level1.place_at(Enemy("Goblin", 50, 0, 8), 2, 2) 
        level1.add_item("healing potion")
        level1.add_exit("north", self.create_cave_level(treasure_room))
        
        return level1
    
    def create_cave_level(self, treasure_room):
        level2 = Level("Dark Cave", "The cave is filled with treasures but guarded by a troll.", 7, 7)
        level2.place_at(Enemy("Troll", 100, 0, 20), 3, 3)
        level2.add_item("magic sword")
        level2.add_exit("exit", treasure_room)

        return level2

    def create_final_level(self):
        return Level("Treasure Room", "You've won! Gold everywhere.", 3, 3)
    
    def run(self):
        print("Welcome to the Adventure Game!")
        while not self.game_over and self.player.is_alive:
            self.current_level.enemies = [e for e in self.current_level.enemies if e.is_alive]
            self.current_level.display()
            action = input("\nWhat do you do? (attack/explore/heal/move [direction]/w/a/s/d/quit): ").strip().lower()

            if action == "quit":
                self.game_over = True
                break
            elif action == "attack" and self.current_level.enemies:
                enemy = self.current_level.enemies[0]
                self.player.attack_target(enemy)
                if enemy.is_alive:
                    enemy.attack_target(self.player)
                if not any(e.is_alive for e in self.current_level.enemies):
                    print("All enemes defeated! New paths open.")

            elif action == "explore":
                if self.current_level.items:
                    item = self.current_level.remove_item("healing potion") or self.current_level.remove_item("magic sword")
                    if item:
                        self.player.add_item(item)
                        if item == "healing potion":
                            self.player.heal(50)
                        elif item == "magic sword":
                            self.player.attack += 10
                            print("Attack boosted!")
                    else:
                        print("Couldn't find anything useful here.")
                    
                else:
                    print("Nothing to find here.")
            
            elif action in ["w", "a", "s", "d"]:
                moves = {"w": (0, -1), "a": (-1, 0), "s": (0, 1), "d": (1, 0)}
                dx, dy = moves[action]
                self.player.move(dx, dy, self.current_level)
            
            elif action.startswith("move "):
                direction = action.split(" ", 1)[1]
                if direction in self.current_level.exits:
                    next_level = self.current_level.exits[direction]
                    if next_level:
                        self.current_level = next_level
                        if self.current_level.name == "Treasure Room":
                            print("Congratulations! You win!")
                            self.game_over = True

                            for item in ["gold coins", "enchanted gem"]:
                                self.player.add_item(item)
                    else:
                        print("Dead end.")
                else:
                    print("Can't go that way.")
                
            elif action == "heal" and "healing potion" in self.player.inventory:
                self.player.heal(50)
                self.player.inventory.remove("healing potion")
            else:
                print("Invalid action. Try: attack, explore, heal, move [direction], w/a/s/d, status, quit.")

            if not self.player.is_alive:
                print("Game over! You died.")
                self.game_over = True

if __name__ == "__main__":
    game = Game()
    game.run()