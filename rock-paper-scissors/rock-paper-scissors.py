import random


def read_ratings(file_name):
    ratings = {}
    try:
        with open(file_name, encoding="utf-8") as file:
            for line in file:
                user_name, rating = line.rsplit(maxsplit=1)
                ratings[user_name] = int(rating)
    except FileNotFoundError:
        pass
    return ratings


def read_options(default_options):
    text = input("> ").strip()
    if text == "":
        return default_options
    return [option.strip() for option in text.split(",")]


def build_beaten_by(options):
    beaten_by = {}
    half = len(options) // 2
    for index, option in enumerate(options):
        others = options[index + 1:] + options[:index]
        beaten_by[option] = others[:half]
    return beaten_by


def get_result(beaten_by, user_option, computer_option):
    if user_option == computer_option:
        return "draw"
    if computer_option in beaten_by[user_option]:
        return "lose"
    return "win"


def print_result(result, computer_option):
    if result == "draw":
        print(f"There is a draw ({computer_option})")
    elif result == "lose":
        print(f"Sorry, but the computer chose {computer_option}")
    else:
        print(f"Well done. The computer chose {computer_option} and failed")


default_options = ["rock", "paper", "scissors"]
points = {"win": 100, "draw": 50, "lose": 0}

name = input("Enter your name: > ").strip()
print(f"Hello, {name}")
ratings = read_ratings("rating.txt")
score = ratings.get(name, 0)

beaten_by = build_beaten_by(read_options(default_options))
print("Okay, let's start")

while True:
    user_option = input("> ")

    if user_option == "!exit":
        print("Bye!")
        break
    elif user_option == "!rating":
        print(f"Your rating: {score}")
    elif user_option in beaten_by:
        computer_option = random.choice(list(beaten_by))
        result = get_result(beaten_by, user_option, computer_option)
        print_result(result, computer_option)
        score += points[result]
    else:
        print("Invalid input")
