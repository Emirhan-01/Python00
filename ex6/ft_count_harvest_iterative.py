def ft_count_harvest_iterative() -> None:
    stop = int(input("Days until harvest: ")) + 1
    for i in range(1, stop):
        print("Day", i)
    print("Harvest time!")
