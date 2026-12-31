"""Cow: inek sınıfı."""
from farm.animal import Animal


class Cow(Animal):
    """Bir ineği temsil eder."""

    def __init__(self):
        super().__init__()
        self.milk = 0

    def talk(self):
        """İneğin sesini döner."""
        return "moo"

    def feed(self):
        """İneği besler ve 2 litre süt ekler."""
        super().feed()
        self.milk += 2
