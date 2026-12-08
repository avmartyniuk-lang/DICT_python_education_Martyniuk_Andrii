class CoffeeMachine:
    def __init__(self, water, milk, beans, cups, money):
        self.water = water
        self.milk = milk
        self.beans = beans
        self.cups = cups
        self.money = money
        self.state = "choosing_action"
        self.fill_step = 0
        self.add_water = 0
        self.add_milk = 0
        self.add_beans = 0

    def show_state(self):
        print("The coffee machine has:")
        print(f"{self.water} of water")
        print(f"{self.milk} of milk")
        print(f"{self.beans} of coffee beans")
        print(f"{self.cups} of disposable cups")
        print(f"{self.money} of money")

    def ask_action(self):
        print("Write action (buy, fill, take, remaining, exit):")

    def process(self, text):
        if self.state == "choosing_action":
            self.process_action(text)
        elif self.state == "choosing_coffee":
            self.process_coffee(text)
        elif self.state == "filling":
            self.process_fill(text)

    def process_action(self, text):
        if text == "buy":
            print("What do you want to buy? 1 - espresso, 2 - latte, 3 - cappuccino, back - to main menu:")
            self.state = "choosing_coffee"
        elif text == "fill":
            print("Write how many ml of water do you want to add:")
            self.fill_step = 1
            self.state = "filling"
        elif text == "take":
            print(f"I gave you {self.money}")
            self.money = 0
            self.ask_action()
        elif text == "remaining":
            self.show_state()
            self.ask_action()
        elif text == "exit":
            self.state = "stopped"
        else:
            self.ask_action()

    def process_coffee(self, text):
        if text == "1":
            print(self.make_coffee(250, 0, 16, 4))
        elif text == "2":
            print(self.make_coffee(350, 75, 20, 7))
        elif text == "3":
            print(self.make_coffee(200, 100, 12, 6))
        elif text != "back":
            print("Wrong choice")
        self.state = "choosing_action"
        self.ask_action()

    def make_coffee(self, need_water, need_milk, need_beans, price):
        if self.water < need_water:
            return "Sorry, not enough water!"
        if self.milk < need_milk:
            return "Sorry, not enough milk!"
        if self.beans < need_beans:
            return "Sorry, not enough coffee beans!"
        if self.cups < 1:
            return "Sorry, not enough disposable cups!"

        self.water = self.water - need_water
        self.milk = self.milk - need_milk
        self.beans = self.beans - need_beans
        self.cups = self.cups - 1
        self.money = self.money + price
        return "I have enough resources, making you a coffee!"

    def process_fill(self, text):
        amount = int(text)
        if self.fill_step == 1:
            self.add_water = amount
            print("Write how many ml of milk do you want to add:")
            self.fill_step = 2
        elif self.fill_step == 2:
            self.add_milk = amount
            print("Write how many grams of coffee beans do you want to add:")
            self.fill_step = 3
        elif self.fill_step == 3:
            self.add_beans = amount
            print("Write how many disposable cups of coffee do you want to add:")
            self.fill_step = 4
        else:
            self.water = self.water + self.add_water
            self.milk = self.milk + self.add_milk
            self.beans = self.beans + self.add_beans
            self.cups = self.cups + amount
            self.state = "choosing_action"
            self.ask_action()


machine = CoffeeMachine(400, 540, 120, 9, 550)

machine.ask_action()
while machine.state != "stopped":
    user_input = input("> ")
    machine.process(user_input)
