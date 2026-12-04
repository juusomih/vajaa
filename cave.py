from shop import open_shop

def enter_cave():
    print("You enter the cave")
    print("You have to choose left, right or middle")

    choice = input("Choose path: ")

    if choice == "left":
        print("You encounter a giant spider and she eats you")
    elif choice == "right":
        print("You find a chest with full of rubies")
        print("You leave the cave")
    elif choice == "middle":
        print("You get lost and die of thirst")
    else:
        print("Try again")


if __name__ == "__main__":
    enter_cave()