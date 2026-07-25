def ft_harvest_total() -> None:
    d1 = int(input("Day 1 harvest: "))
    d2 = int(input("Day 2 harvest: "))
    d3 = int(input("Day 3 harvest: "))

    if d1 >= 0 and d2 >= 0 and d3 >= 0:
        print("Total harvest:", d1 + d2 + d3)
    else:
        print("!!! Please enter valid harvest amounts !!!")
