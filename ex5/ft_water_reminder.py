def ft_water_reminder() -> None:
    day = int(input("Days since last watering: "))
    if day > 2:
        print("Water the plants!")
    elif day < 0:
        print("!!! Please enter a valid number of days !!!")
    else:
        print("Plants are fine")
