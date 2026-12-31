"""Chicken: tavuk sınıfı."""
from farm.animal import Animal


class Chicken(Animal):
    """Bir tavuğu temsil eder."""

    def __init__(self, gender):
        super().__init__()
        self.gender = gender
        self.eggs = 0

    def talk(self):
        """Cinsiyete göre tavuğun sesini döner."""
        if self.gender == "female":
            return "cluck cluck"
        return "cock-a-doodle-doo"

    def feed(self):
        """Tavuğu besler, dişiyse 2 yumurta ekler."""
        super().feed()
        if self.gender == "female":
            self.eggs += 2
