import random


def bot_move(pencils):
    if pencils % 4 == 1:
        if pencils == 1:
            return 1
        return random.randint(1, 3)
    elif pencils % 4 == 0:
        return 3
    elif pencils % 4 == 3:
        return 2
    else:
        return 1


def player_move(pencils):
    while True:
        try:
            take = int(input("> "))
        except ValueError:
            print("Possible values: '1', '2' or '3'")
            continue

        if take < 1 or take > 3:
            print("Possible values: '1', '2' or '3'")
            continue

        if take > pencils:
            print("Too many pencils were taken")
            continue

        return take


print("How many pencils would you like to use:")
while True:
    try:
        pencils = int(input("> "))
    except ValueError:
        print("The number of pencils should be numeric")
        continue

    if pencils < 0:
        print("The number of pencils should be numeric")
        continue

    if pencils == 0:
        print("The number of pencils should be positive")
        continue

    break

print("Who will be the first (John, Jack):")
while True:
    player = input("> ")
    if player == "John" or player == "Jack":
        break
    print("Choose between 'John' and 'Jack'")

while True:
    print("|" * pencils)

    if player == "John":
        print("John's turn!")
        take = player_move(pencils)
    else:
        print("Jack's turn:")
        take = bot_move(pencils)
        print(take)

    pencils = pencils - take

    if player == "John":
        player = "Jack"
    else:
        player = "John"

    if pencils == 0:
        print(f"{player} won!")
        break
