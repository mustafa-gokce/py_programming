"""
Look up the number of moons and the length of a year of the four inner planets.
"""

# the planets in their order from the Sun, a year is counted in days on Earth
PLANETS = (
    {"name": "Mercury", "moons": 0, "year_days": 88},
    {"name": "Venus", "moons": 0, "year_days": 225},
    {"name": "Earth", "moons": 1, "year_days": 365},
    {"name": "Mars", "moons": 2, "year_days": 687},
)


def get_line(planet: dict[str, str | int]) -> str:
    """
    Get the line of one planet, with its moons and the length of its year.
    """
    return f"{planet['name']}: moons {planet['moons']}, year {planet['year_days']} days"


def main() -> None:
    """
    Print one planet, then its name, then one line for each planet.
    """
    # show one planet, the index picks a dictionary and the key picks one of its values
    print(PLANETS[2])
    print(PLANETS[2]["name"])

    # show every planet, all dictionaries have the same keys
    for planet in PLANETS:
        print(get_line(planet))


if __name__ == "__main__":
    main()
