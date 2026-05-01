name = input("What's your name?").strip().title()

# split user's name into first name and last name
last, first = name.split(" ")

print(f"hello, {first}")