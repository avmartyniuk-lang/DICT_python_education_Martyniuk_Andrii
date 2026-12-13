import random


def read_level():
    while True:
        print("Which level do you want? Enter a number:")
        print("1 - simple operations with numbers 2-9")
        print("2 - integral squares of 11-29")
        level = input("> ")
        if level == "1" or level == "2":
            return level
        print("Incorrect format.")


def calculate(first, operation, second):
    if operation == "+":
        return first + second
    elif operation == "-":
        return first - second
    else:
        return first * second


def create_task(level):
    if level == "1":
        first = random.randint(2, 9)
        second = random.randint(2, 9)
        operation = random.choice(["+", "-", "*"])
        question = f"{first} {operation} {second}"
        return question, calculate(first, operation, second)
    else:
        number = random.randint(11, 29)
        return str(number), number ** 2


def read_answer():
    while True:
        try:
            return int(input("> "))
        except ValueError:
            print("Incorrect format.")


def run_test(level, tasks_count):
    mark = 0
    for i in range(tasks_count):
        question, correct_answer = create_task(level)
        print(question)
        if read_answer() == correct_answer:
            print("Right!")
            mark += 1
        else:
            print("Wrong!")
    return mark


def get_description(level):
    if level == "1":
        return "simple operations with numbers 2-9"
    else:
        return "integral squares of 11-29"


def save_result(mark, tasks_count, level):
    name = input("What is your name?\n> ")
    with open("results.txt", "a", encoding="utf-8") as file:
        file.write(f"{name}: {mark}/{tasks_count} in level {level} ({get_description(level)}).\n")
    print('The results are saved in "results.txt".')


tasks_count = 5
level = read_level()
mark = run_test(level, tasks_count)

print(f"Your mark is {mark}/{tasks_count}.")
print("Would you like to save your result to the file? Enter yes or no.")
choice = input("> ")

if choice in ["yes", "YES", "y", "Yes"]:
    save_result(mark, tasks_count, level)
