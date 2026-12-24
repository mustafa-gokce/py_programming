"""
Plan guided tours with a limited number of seats.
"""

# title, day and seats, the third line has a tour that is planned already
TOUR_LINES = ("Harbour; Monday; 12", "Old Town; Friday; 20", "Harbour; Monday; 16")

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

    def __len__(self) -> int:
        """
        Get how many people take part.
        """
        return len(self._names)

    def __eq__(self, other: object) -> bool:
        """
        Get whether both tours have the same title and the same day.
        """
        # other must be a tour too, not a number or a text
        if not isinstance(other, Tour):
            return False

        # expose the answer, the seats play no part
        return self.title == other.title and self.day == other.day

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

    def __repr__(self) -> str:
        """
        Get the text that a list shows for a tour.
        """
        return f'Tour("{self.title}", "{self.day}", {self.seats})'


def add_tour(planned_tours: list[Tour], new_tour: Tour) -> bool:
    """
    Add a tour that is not planned yet, and get whether it was added.
    """
    # the tour must be new, in compares each one with the == of our class
    if new_tour in planned_tours:
        return False

    # add the tour
    planned_tours.append(new_tour)

    # expose the success
    return True


def main() -> None:
    """
    Create each tour only once, sign up the visitors for the first one, and print all.
    """
    tours = [Tour(title="Tower", day="Sunday", seats=2)]

    # add the tours, one that is planned already is only named
    for line in TOUR_LINES:
        new_tour = Tour.from_text(line)
        if not add_tour(planned_tours=tours, new_tour=new_tour):
            print(f"Planned already: {new_tour.title}, {new_tour.day}")

    # sign up the visitors, the first tour is full then
    for name in VISITORS:
        tours[0].sign_up(name)

    # show the tours, then how many people take part in the first one
    for tour in tours:
        print(tour)
    print(f"People on the first tour: {len(tours[0])}")

    # show the full tours, a list prints its objects with __repr__
    print(f"Full tours: {[tour for tour in tours if tour.free_seats == 0]}")


if __name__ == "__main__":
    main()
