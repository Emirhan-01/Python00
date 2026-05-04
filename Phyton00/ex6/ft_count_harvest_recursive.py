total_day = int(input("Days until harvest: "))
i = int(0)

def ft_count_harvest_recursive():
    day = total_day
    if total_day != 0 & day > 0:
        print("Day ", i)
        i + 1
        day - 1
        ft_count_harvest_recursive(i)
        