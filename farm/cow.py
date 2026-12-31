"""Cow: inek sınıfı."""
from farm.animal import Animal


class Cow(Animal):
    """Bir ineği temsil eder."""

    def talk(self):
        """İneğin sesini döner."""
        return "moo"
