import random
import time

players = ["AI Player 1", "AI Player 2", "AI Player 3", "AI Player 4"]
glory = {player: 0 for player in players}

for match in range(1, 6):
    print(f"\n🔥 Match {match} started!")

    for player in players:
        points = random.randint(1, 10)
        glory[player] += points
        print(f"{player}: +{points} points")

    print("Total Glory:", sum(glory.values()))
    time.sleep(2)

print("\n✅ Simulation completed!")
