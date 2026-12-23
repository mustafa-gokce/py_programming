def add_visits(old_count: int, more: int) -> int:
    count = old_count + more
    return count


# add 20 visits, the function changes only its own count
count = int(input("Visits until now: "))
total = add_visits(count, 20)
print(f"Before: {count}")
print(f"After: {total}")
