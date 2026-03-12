class GameEngine:

    def __init__(self):
        self.players = {}

    def add_player(self, name):
        self.players[name] = {"x": 0, "y": 0}
        print(name, "joined the game")

    def move_player(self, name, direction):

        if name not in self.players:
            print("Player not found")
            return

        if direction == "up":
            self.players[name]["y"] += 1

        elif direction == "down":
            self.players[name]["y"] -= 1

        elif direction == "left":
            self.players[name]["x"] -= 1

        elif direction == "right":
            self.players[name]["x"] += 1

        pos = self.players[name]
        print(name, "moved to position:", pos)

    def show_players(self):

        print("\nPlayers in game:")
        for p, pos in self.players.items():
            print(p, "->", pos)


engine = GameEngine()

while True:

    print("\n1 Add Player")
    print("2 Move Player")
    print("3 Show Players")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter player name: ")
        engine.add_player(name)

    elif choice == "2":
        name = input("Enter player name: ")
        direction = input("Move (up/down/left/right): ")
        engine.move_player(name, direction)

    elif choice == "3":
        engine.show_players()

    elif choice == "4":
        break

    else:
        print("Invalid choice")
