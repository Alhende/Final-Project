def get_choice(max_choice):
    while True:
        try:
            choice = int(input(f"Enter a number (1-{max_choice}): "))

            if 1 <= choice <= max_choice:
                return choice

        except ValueError:
            pass

        print(f"Invalid choice. Please enter a number from 1 to {max_choice}.")


def run_game():
    rooms = [
        "Room of Unsent Letters",
        "Hall of Missing Cities",
        "Basement of Broken Clocks"
    ]

    print("The Museum of Things That Never Happened")
    print("You wake up in the Main Museum Hall at 2:17 AM.")
    print("The Curator tells you to choose an exhibit.")

    while True:
        print("\nMain Museum Hall")
        print("1. Room of Unsent Letters")
        print("2. Hall of Missing Cities")
        print("3. Basement of Broken Clocks")
        print("4. Quit")

        choice = get_choice(4)

        if choice == 4:
            break

        # Menu numbers start at 1, but list indexes start at 0.
        room = rooms[choice - 1]
        print(f"\nYou enter the {room}.")
        print("1. Return to the Main Museum Hall")
        print("2. Quit")

        room_choice = get_choice(2)

        if room_choice == 2:
            break

    print("Thanks for playing!")
