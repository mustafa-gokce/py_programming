"""
Plan guided tours with a limited number of seats.
"""

TOUR_LINES = ("Harbour; Monday; 12", "Old Town; Friday; 20")  # title, day and seats


class Tour:
    """
    Guided tour with a number that no other tour has.
    """

    next_number = 1  # number of the next tour, all tours share it

    def __init__(self, title: str, day: str, seats: int) -> None:
        """
        Create a tour with the next number.
        """
        self.title = title  # what the visitors see
        self.day = day  # day of the week
        self.seats = seats  # how many people can take part
        self.number = Tour.next_number  # stays the same for this tour

        # raise the number for all tours, self would change only this one
        Tour.next_number += 1

    @classmethod
    def from_text(cls, text: str) -> "Tour":
        """
        Create a tour from a line such as "Harbour; Monday; 12".
        """
        title, day, seats = text.split("; ")

        # expose the tour, cls is the class itself
        return cls(title=title, day=day, seats=int(seats))

    def __str__(self) -> str:
        """
        Get the line that print shows for a tour.
        """
        return f"{self.number}: {self.title}, {self.day}, {self.seats} seats"


def main() -> None:
    """
    Create one tour from its values and the others from lines, and print them.
    """
    tours = [Tour(title="Tower", day="Sunday", seats=2)]
    tours.extend([Tour.from_text(line) for line in TOUR_LINES])

    # show the tours and the number that comes next
    for tour in tours:
        print(tour)
    print(f"Next number: {Tour.next_number}")


if __name__ == "__main__":
    main()
