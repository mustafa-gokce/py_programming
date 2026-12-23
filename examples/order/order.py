def get_order(dish: str, size: str = "medium", spicy: bool = False) -> str:
    if spicy:
        return f"{dish}, {size}, spicy"
    return f"{dish}, {size}"


# only dish has no default value, so each call has to give it
print(get_order("Soup"))
print(get_order(dish="Rice", size="large"))
print(get_order(dish="Curry", size="small", spicy=True))
