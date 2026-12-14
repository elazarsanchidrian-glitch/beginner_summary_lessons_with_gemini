

print("Type stop to exit, p to purr, or press Enter, type 'meow', 'm', or 'miaow' to meow!.")

while True:
    command = input("Command: ").strip().lower()


    if command == "stop":
        print("The cat went to sleep.")
        break

    elif command == "p":
        print("Purrrrr!")


    elif command in ("", "meow", "m", "miaow"):

        print("Meow!")


    else:
        print("Hiss!")


