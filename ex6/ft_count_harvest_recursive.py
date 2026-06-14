def ft_count_harvest_recursive():
    total = int(input("Days until harvest: "))
    i = 1

    def ft_printer(i):
        if i <= total:
            print("Day", i)
            ft_printer(i + 1)
        else:
            print("Harvest time!")

    ft_printer(1)
