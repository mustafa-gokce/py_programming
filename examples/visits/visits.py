def add_visits(count: int, more: int) -> int:
    count += more
    return count


# count stays 100, the function changes only its own variable
count = 100
total = add_visits(count, 20)
print(f"Before: {count}")
print(f"After: {total}")
