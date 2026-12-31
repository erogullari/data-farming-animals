"""Animal: tüm hayvanların ortak ebeveyn sınıfı."""
# pylint: disable=too-few-public-methods


class Animal:
    """Bir hayvanı temsil eder."""

    def __init__(self):
        self.energy = 0

    def feed(self):
        """Hayvanı besler ve enerjisini 1 artırır."""
        self.energy += 1
