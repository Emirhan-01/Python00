def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    unit = unit.lower()
    if unit == "packets":
        unit = "packets available"
        print(seed_type.capitalize(), quantity, unit)

    elif unit == "grams":
        unit = "grams total"
        print(seed_type.capitalize(), quantity, unit)

    elif unit == "area":
        unit = "square meters"
        print(seed_type.capitalize(), quantity, unit)
    else:
        unit = "Unknown unit type"
        print(unit)
