def get_order(dish: str, size: str = "medium", spicy: bool = False) -> str:
    if spicy:
        return f"{dish}, {size}, spicy"
    return f"{dish}, {size}"


# show three orders, dish has no default and must be given
print(get_order("Soup"))
print(get_order(dish="Rice", size="large"))
print(get_order(dish="Curry", size="small", spicy=True))
