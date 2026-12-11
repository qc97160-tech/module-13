def print_players(players):
    print(f"{'Player':<12}{'Average':>8}")
    print("-" * 20)
    for name in players:
        print(f"{name:<12}{players[name]:>8.3f}")

players = {}

file = open("players.txt", "r")

for line in file:
    name = line.strip()
    players[name] = float(file.readline())

file.close()

print_players(players)
