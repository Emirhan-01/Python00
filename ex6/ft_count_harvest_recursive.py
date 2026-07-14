def ft_count_harvest_recursive() -> None:
    total = int(input("Days until harvest: "))

    def ft_printer(i: int) -> None:
        if i <= total:
            print("Day", i)
            ft_printer(i + 1)
        else:
            print("Harvest time!")

    ft_printer(1)
