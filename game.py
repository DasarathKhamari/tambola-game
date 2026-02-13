import random

players = {}
num_players = int(input("Enter number of players: "))

for i in range(num_players):
    name = input(f"Enter name of Player {i+1}: ")
    ticket = random.sample(range(1, 91), 15)

    players[name] = {
        "ticket": ticket,
        "marked": set()
    }

print("\nTickets Generated\n")
for name, data in players.items():
    print(name, ":", sorted(data["ticket"]))

numbers = list(range(1, 91))
random.shuffle(numbers)

print("\nGame Started")
print("Rule -> First player to match 5 numbers wins\n")

for num in numbers:

    input("Press ENTER to call next number... ")
    print("Number Called:", num)

    for name, data in players.items():

        if num in data["ticket"]:
            data["marked"].add(num)
            print(f"{name} matched ({len(data['marked'])}/5)")

            if len(data["marked"]) == 5:
                print("\nWINNER:", name)
                print("Matched Numbers:", sorted(data["marked"]))
                print("\nGame Over")
                exit()

    print("-" * 40)
