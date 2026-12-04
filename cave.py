from shop import open_shop

def enter_cave():
    print("You enter the cave")
    print("You have to choose left, right or middle")

    choice = input("Choose path: ")

    if choice == choice.lower():
        print("You encounter a giant spider and she eats you")
    elif choice == choice.lower():
        print("You find a chest with full of rubies")
    elif choice == choice.lower():
        print("You get lost and die of thirst")
    else:
        print("You leave the cave")

    print("You leave the cave")

if __name__ == "__main__":
    print(enter_cave)