# Battleship - Board Class
# Psycho Programmer

from battleship.ship import Ship

class Board:
    def __init__(self, size=10):
        """Initializes the board."""
        self.size = size
        # Grid: '~' for water, 'S' for ship part, 'X' for hit, 'O' for miss
        self.grid = [['~' for _ in range(size)] for _ in range(size)]
        self.ships_info = [] # To store ship objects and their coordinates

    def place_ship(self, ship, row, col, orientation):
        """
        Places a ship on the board.
        Returns True if placed successfully, False otherwise.
        """
        coords = []
        if orientation == 'horizontal':
            if col + ship.length > self.size:
                return False
            for i in range(ship.length):
                if self.grid[row][col + i] != '~':
                    return False # Collision
                coords.append((row, col + i))
        elif orientation == 'vertical':
            if row + ship.length > self.size:
                return False
            for i in range(ship.length):
                if self.grid[row + i][col] != '~':
                    return False # Collision
                coords.append((row + i, col))
        else:
            raise ValueError("Orientation must be 'horizontal' or 'vertical'")

        # Place the ship
        for r, c in coords:
            self.grid[r][c] = 'S'
        self.ships_info.append({'ship': ship, 'coords': coords})
        return True

    def receive_attack(self, row, col):
        """
        Receives an attack at a given coordinate.
        Returns ('hit', ship) if a ship is hit, ('miss', None) if it's a miss,
        and (None, None) if the spot was already attacked.
        """
        if not (0 <= row < self.size and 0 <= col < self.size):
            raise ValueError("Coordinates out of bounds.")

        cell = self.grid[row][col]

        if cell == 'X' or cell == 'O':
            return None, None # Already attacked

        if cell == 'S':
            self.grid[row][col] = 'X' # Mark as hit
            for ship_info in self.ships_info:
                if (row, col) in ship_info['coords']:
                    ship_hit = ship_info['ship']
                    ship_hit.hit()
                    return 'hit', ship_hit
        else: # cell == '~'
            self.grid[row][col] = 'O' # Mark as miss
            return 'miss', None

    def all_ships_sunk(self):
        """Checks if all ships on the board have been sunk."""
        return all(info['ship'].is_sunk() for info in self.ships_info)

    def display(self, hide_ships=False):
        """Displays the board, hiding ship locations if specified."""
        header = '  ' + ' '.join(map(str, range(self.size)))
        print(header)
        for i, row in enumerate(self.grid):
            display_row = []
            for cell in row:
                if hide_ships and cell == 'S':
                    display_row.append('~')
                else:
                    display_row.append(cell)
            print(f'{i} ' + ' '.join(display_row))