# Battleship - Player Class
# Psycho Programmer

from battleship.board import Board

class Player:
    def __init__(self, name):
        """Initializes the player."""
        self.name = name
        self.primary_board = Board()
        self.tracking_board = Board() # To track shots against the opponent

    def get_attack_coords(self):
        """
        Gets attack coordinates from the player.
        Returns a tuple (row, col).
        """
        while True:
            try:
                coord_str = input(f"{self.name}, enter coordinates to attack (row,col): ")
                row, col = map(int, coord_str.strip().split(','))
                if not (0 <= row < self.primary_board.size and 0 <= col < self.primary_board.size):
                    print("Coordinates out of bounds. Try again.")
                    continue
                return row, col
            except ValueError:
                print("Invalid format. Please use row,col (e.g., 3,4).")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")

    def place_ships(self, ships_to_place):
        """Allows the player to place their ships on the board."""
        print(f"\n--- {self.name}, place your ships ---")
        for ship in ships_to_place:
            placed = False
            while not placed:
                self.primary_board.display()
                print(f"Placing {ship.name} (length {ship.length})")
                try:
                    pos_str = input(f"Enter start coordinate (row,col): ")
                    row, col = map(int, pos_str.strip().split(','))
                    orientation = input("Enter orientation (horizontal/vertical): ").lower()
                    if orientation not in ['horizontal', 'vertical']:
                        print("Invalid orientation. Try again.")
                        continue

                    if self.primary_board.place_ship(ship, row, col, orientation):
                        print(f"{ship.name} placed.")
                        placed = True
                    else:
                        print("Invalid placement. Ship collides with another or is out of bounds.")
                except ValueError:
                    print("Invalid coordinate format. Please use row,col.")
                except Exception as e:
                    print(f"An error occurred: {e}")