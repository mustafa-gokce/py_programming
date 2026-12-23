"""
Look up the number of moons and the length of a year of the four inner planets.
"""


def main() -> None:
    """
    Print one planet, then its name, then one line for each planet.
    """
    # one dictionary for each planet, in the order from the Sun, a year is counted in days on Earth
    planets = [
        {"name": "Mercury", "moons": 0, "year_days": 88},
        {"name": "Venus", "moons": 0, "year_days": 225},
        {"name": "Earth", "moons": 1, "year_days": 365},
        {"name": "Mars", "moons": 2, "year_days": 687},
    ]

    # the index picks a dictionary, then the key picks one of its values
    print(planets[2])
    print(planets[2]["name"])

    # every dictionary has the same keys, so one line of code fits each planet
    for planet in planets:
        print(f"{planet['name']}: moons {planet['moons']}, year {planet['year_days']} days")


if __name__ == "__main__":
    main()
