# Battleship - Board Test
# Psycho Programmer

import unittest
from battleship.board import Board
from battleship.ship import Ship

class TestBoard(unittest.TestCase):

    def setUp(self):
        """Set up a new board for each test."""
        self.board = Board()
        self.ship1 = Ship("Test Ship 1", 3)
        self.ship2 = Ship("Test Ship 2", 4)

    def test_board_initialization(self):
        """Test if the board is initialized correctly."""
        self.assertEqual(self.board.size, 10)
        self.assertEqual(len(self.board.grid), 10)
        self.assertEqual(len(self.board.grid[0]), 10)
        self.assertTrue(all(cell == '~' for row in self.board.grid for cell in row))

    def test_place_ship_horizontal_valid(self):
        """Test valid horizontal ship placement."""
        self.assertTrue(self.board.place_ship(self.ship1, 0, 0, 'horizontal'))
        self.assertEqual(self.board.grid[0][0], 'S')
        self.assertEqual(self.board.grid[0][1], 'S')
        self.assertEqual(self.board.grid[0][2], 'S')
        self.assertEqual(self.board.grid[0][3], '~')

    def test_place_ship_vertical_valid(self):
        """Test valid vertical ship placement."""
        self.assertTrue(self.board.place_ship(self.ship1, 0, 0, 'vertical'))
        self.assertEqual(self.board.grid[0][0], 'S')
        self.assertEqual(self.board.grid[1][0], 'S')
        self.assertEqual(self.board.grid[2][0], 'S')
        self.assertEqual(self.board.grid[3][0], '~')

    def test_place_ship_out_of_bounds(self):
        """Test placing a ship out of the board's bounds."""
        self.assertFalse(self.board.place_ship(self.ship1, 0, 8, 'horizontal'))
        self.assertFalse(self.board.place_ship(self.ship1, 8, 0, 'vertical'))

    def test_place_ship_collision(self):
        """Test placing a ship where another ship already exists."""
        self.board.place_ship(self.ship1, 1, 1, 'horizontal')
        self.assertFalse(self.board.place_ship(self.ship2, 0, 2, 'vertical')) # Collision at (1, 2)

    def test_receive_attack_hit(self):
        """Test a successful hit on a ship."""
        self.board.place_ship(self.ship1, 1, 1, 'horizontal')
        result, ship_hit = self.board.receive_attack(1, 2)
        self.assertEqual(result, 'hit')
        self.assertIs(ship_hit, self.ship1)
        self.assertEqual(self.board.grid[1][2], 'X')
        self.assertEqual(self.ship1.hits, 1)

    def test_receive_attack_miss(self):
        """Test a miss."""
        result, ship_hit = self.board.receive_attack(5, 5)
        self.assertEqual(result, 'miss')
        self.assertIsNone(ship_hit)
        self.assertEqual(self.board.grid[5][5], 'O')

    def test_receive_attack_already_attacked(self):
        """Test attacking a coordinate that has already been attacked."""
        self.board.receive_attack(5, 5) # A miss
        result, _ = self.board.receive_attack(5, 5)
        self.assertIsNone(result)

    def test_all_ships_sunk(self):
        """Test the all_ships_sunk method."""
        self.board.place_ship(self.ship1, 0, 0, 'horizontal')
        self.assertFalse(self.board.all_ships_sunk())
        self.board.receive_attack(0, 0)
        self.board.receive_attack(0, 1)
        self.board.receive_attack(0, 2)
        self.assertTrue(self.ship1.is_sunk())
        self.assertTrue(self.board.all_ships_sunk())

if __name__ == '__main__':
    unittest.main()