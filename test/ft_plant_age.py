def ft_plant_age() -> None:
    days = int(input("Enter plant age in days: "))
    if days > 60:
        print("Plant is ready to harvest!")
    elif days < 0:
        print("!!! Please enter a valid number of days !!!")
    else:
        print("Plant needs more time to grow.")
