# Battleship - Ship Test
# Psycho Programmer

import unittest
from battleship.ship import Ship

class TestShip(unittest.TestCase):

    def setUp(self):
        """Set up a new ship for each test."""
        self.ship = Ship("Destroyer", 2)

    def test_ship_initialization(self):
        """Test if the ship is initialized correctly."""
        self.assertEqual(self.ship.name, "Destroyer")
        self.assertEqual(self.ship.length, 2)
        self.assertEqual(self.ship.hits, 0)

    def test_hit(self):
        """Test the hit method."""
        self.ship.hit()
        self.assertEqual(self.ship.hits, 1)
        self.ship.hit()
        self.assertEqual(self.ship.hits, 2)

    def test_is_sunk_false(self):
        """Test if the ship is not sunk."""
        self.ship.hit()
        self.assertFalse(self.ship.is_sunk())

    def test_is_sunk_true(self):
        """Test if the ship is sunk."""
        self.ship.hit()
        self.ship.hit()
        self.assertTrue(self.ship.is_sunk())

    def test_is_sunk_on_new_ship(self):
        """Test that a new ship is not sunk."""
        self.assertFalse(self.ship.is_sunk())

if __name__ == '__main__':
    unittest.main()