def print_help():
    print("Available formatters: plain bold italic header link inline-code ordered-list unordered-list new-line")
    print("Special commands: !help !done")


def make_plain():
    return input("Text: > ")


def make_bold():
    return "**" + input("Text: > ") + "**"


def make_italic():
    return "*" + input("Text: > ") + "*"


def make_inline_code():
    return "`" + input("Text: > ") + "`"


def make_header():
    while True:
        level = int(input("Level: > "))
        if 1 <= level <= 6:
            break
        print("The level should be within the range of 1 to 6")
    text = input("Text: > ")
    return "#" * level + " " + text + "\n"


def make_link():
    label = input("Label: > ")
    url = input("URL: > ")
    return "[" + label + "](" + url + ")"


def make_new_line():
    return "\n"


def make_list(ordered):
    while True:
        rows = int(input("Number of rows: > "))
        if rows > 0:
            break
        print("The number of rows should be greater than zero")
    result = ""
    for i in range(1, rows + 1):
        text = input("Row #" + str(i) + ": > ")
        if ordered:
            result += str(i) + ". " + text + "\n"
        else:
            result += "* " + text + "\n"
    return result


def apply_formatter(formatter):
    if formatter == "plain":
        return make_plain()
    elif formatter == "bold":
        return make_bold()
    elif formatter == "italic":
        return make_italic()
    elif formatter == "inline-code":
        return make_inline_code()
    elif formatter == "header":
        return make_header()
    elif formatter == "link":
        return make_link()
    elif formatter == "ordered-list":
        return make_list(True)
    elif formatter == "unordered-list":
        return make_list(False)
    else:
        return make_new_line()


def save_markdown(markdown):
    with open("output.md", "w", encoding="utf-8") as file:
        file.write(markdown)


FORMATTERS = ["plain", "bold", "italic", "header", "link", "inline-code", "ordered-list", "unordered-list", "new-line"]

markdown = ""

while True:
    choice = input("Choose a formatter: > ")

    if choice == "!done":
        save_markdown(markdown)
        break
    elif choice == "!help":
        print_help()
    elif choice not in FORMATTERS:
        print("Unknown formatting type or command")
    else:
        markdown += apply_formatter(choice)
        print(markdown)
