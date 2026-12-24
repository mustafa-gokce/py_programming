"""
Plan guided tours with a limited number of seats.
"""

TOUR_LINES = ("Harbour; Monday; 12", "Old Town; Friday; 20")  # title, day and seats
VISITORS = ("Ada", "Ben")  # people who sign up for the first tour


class Tour:
    """
    Guided tour with a number that no other tour has.
    """

    next_number = 1  # number of the next tour, all tours share it

    def __init__(self, title: str, day: str, seats: int) -> None:
        """
        Create a tour with the next number.
        """
        self._title = title  # what the visitors see
        self._day = day  # day of the week
        self._names: list[str] = []  # who takes part, the setter of seats reads it
        self.seats = seats  # how many people can take part, checked by the setter
        self._number = Tour.next_number  # stays the same for this tour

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

    @property
    def title(self) -> str:
        """
        Get the title that the visitors see.
        """
        return self._title

    @property
    def day(self) -> str:
        """
        Get the day of the week.
        """
        return self._day

    @property
    def number(self) -> int:
        """
        Get the number that no other tour has.
        """
        return self._number

    @property
    def seats(self) -> int:
        """
        Get how many people can take part.
        """
        return self._seats

    @seats.setter
    def seats(self, value: int) -> None:
        """
        Set how many people can take part, nobody may lose a seat.
        """
        if value < 1 or value < len(self._names):
            warning_message = f"{value} is too small for the number of seats"
            raise ValueError(warning_message)

        # keep the value in _seats, the name seats belongs to the property
        self._seats = value

    @property
    def free_seats(self) -> int:
        """
        Get how many seats nobody has taken yet.
        """
        return self.seats - len(self._names)

    def sign_up(self, name: str) -> None:
        """
        Give a seat to a person, a full tour refuses the name.
        """
        if self.free_seats == 0:
            warning_message = f"no seat is free for {name}"
            raise ValueError(warning_message)

        # keep the name
        self._names.append(name)

    def __str__(self) -> str:
        """
        Get the line that print shows for a tour.
        """
        seats_as_text = f"{self.free_seats} of {self.seats} seats free"

        # expose the line
        return f"{self.number}: {self.title}, {self.day}, {seats_as_text}"


def main() -> None:
    """
    Create the tours, sign up the visitors for the first one, and print all tours.
    """
    tours = [Tour(title="Tower", day="Sunday", seats=2)]
    tours.extend([Tour.from_text(line) for line in TOUR_LINES])

    # sign up the visitors, the first tour is full then
    for name in VISITORS:
        tours[0].sign_up(name)

    # show the tours and the number that comes next
    for tour in tours:
        print(tour)
    print(f"Next number: {Tour.next_number}")


if __name__ == "__main__":
    main()
