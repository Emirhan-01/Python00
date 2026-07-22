def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    unit = unit.lower()
    if unit == "packets":
        unit = "packets available"
        printer(seed_type.capitalize(), quantity, unit)
        
    elif unit == "grams":
        unit = "grams total"
        printer(seed_type.capitalize(), quantity, unit)
        
    elif unit == "area":
        unit = "square meters"
        printer(seed_type.capitalize(), quantity, unit)
    else:
        unit = "Unknown unit type"
        print(unit)
    
def printer(seed_type: str, quantity: int, unit: str) -> None:
    print(seed_type, quantity, unit)
