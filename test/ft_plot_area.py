def ft_plot_area() -> None:
    n1 = int(input("Enter lenght: "))
    n2 = int(input("Enter width: "))

    if n1 > 0 and n2 > 0:
        print("Plot area:", n1 * n2)
    else:
        print("!!! Please enter valid dimensions !!!")
