def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    unit = unit.lower()
    if unit == "packets":
        unit = "packets available"
    elif unit == "grams":
        unit = "grams total"
    elif unit == "area":
        unit = "square meters"
    else:
        unit = "Unknown unit type"
    print(seed_type.capitalize(), "seeds:", quantity, unit)
