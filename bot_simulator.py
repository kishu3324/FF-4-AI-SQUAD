
import random
import time

players = [
    "AI Player 1",
    "AI Player 2",
    "AI Player 3",
    "AI Player 4"
]

glory = {player: 0 for player in players}

def show_status():
    print("\n===== FF AI SQUAD =====")
    for player in players:
        print(f"🤖 {player}: {glory[player]} Glory")
    print("Total Glory:", sum(glory.values()))

def play_match():
    print("\n🔥 Squad match started!")

    for player in players:
        points = random.randint(1, 10)
        glory[player] += points
        print(player, "earned", points, "simulation points")

    print("Match completed!")
    show_status()

while True:
    play_match()
    time.sleep(5)
