name = input("What is your name? ")
print ("Welcome, ", name)

class Character:
    def __init__(self, name, health):
        self.name = name
        self.health = health
        self.inventory = []

    def show_stats(self):
          print(f"{self.name}")
          print(f"Health", {self.health})
          print(f"inventory", {self.inventory})

    def add_item(self, item):
        self.inventory.append(item)
        print(f"Item was added to your inventory")

    def attack(self, other):
        damage = 20
        other.health -= damage
        print(f"{self.name} attacks {other.name} for {damage} damage!")

def combat(player, enemy):
    while player.health > 0 and dragon.health > 0:
         action = input("Do you ATTACK or RUN?").strip().lower()

         if action == "attack":
              player.attack(dragon)
        elif action == "run":
            print("You got away!")
            start()
        else:
            print("Dont just stand there, do something!")
            combat()




def intro():
    player = Character(name, 100)
    dragon = Character("Dragon", 75)
    print(f"Welcome to the Awesome Adventure Game, {player.name}")
    print("You wake up in a cold and dark room")
    print(f"You feel rested and your health is {player.health}")
    print(f"You check your pockets and your inventory is empty! {player.inventory}")
    print(f"You look around and see your sword and shield")
    player.add_item("Sword")
    player.add_item("Shield")

    print("There is a door on your LEFT and RIGHT")



intro()

def start():

    choice = input("Which direction do you go?").lower().strip()


        # rooms to explore
        # Treasure room
    def treasure_room():
                print("You found the treasure! You win!")
    # Monster room
    def monster_room():
        print("A wild dragon appers")
        print("RAWWWW!")
        print("It looks angry...")
        action = input("Are you going to FIGHT or RUN?").lower().strip()

        if action == "fight":
            print()
        elif action == "Run":
             print("You escaped safely!")
             start()
        else:
            print("You just got ate! You lose!")
               


    if choice == "left":
            treasure_room()
    elif choice == "right":
            monster_room()
    else:
            print("You stand still and ponder what to do next")
            start()

while True:
    start()
    again = input("Play again? (yes/no):").lower().strip()
    intro()
    if again != "yes":
          print("Thanks for playing! Yall come back now ya hear?")