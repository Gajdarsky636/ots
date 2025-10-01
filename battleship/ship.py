# Battleship - Ship Class
# Psycho Programmer

class Ship:
    def __init__(self, name, length):
        self.name = name
        self.length = length
        self.hits = 0

    def hit(self):
        """Registers a hit on the ship."""
        self.hits += 1

    def is_sunk(self):
        """Checks if the ship has been sunk."""
        return self.hits >= self.length