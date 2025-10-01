# Battleship - Game Logic
# Psycho Programmer

from battleship.player import Player
from battleship.ship import Ship

class Game:
    def __init__(self, player1_name="Player 1", player2_name="Player 2"):
        """Initializes the game."""
        self.players = [Player(player1_name), Player(player2_name)]
        self.current_player_idx = 0
        self.fleet = [
            Ship("Carrier", 5),
            Ship("Battleship", 4),
            Ship("Cruiser", 3),
            Ship("Submarine", 3),
            Ship("Destroyer", 2)
        ]

    def setup(self):
        """Sets up the game for both players."""
        for player in self.players:
            # Create a fresh copy of the fleet for each player
            player_fleet = [Ship(s.name, s.length) for s in self.fleet]
            player.place_ships(player_fleet)
            # A little trick to clear the screen between player setups
            print("\n" * 50)
        print("All ships placed. Let the battle begin!")

    def switch_player(self):
        """Switches the current player."""
        self.current_player_idx = 1 - self.current_player_idx

    def play_turn(self):
        """Manages a single turn for the current player."""
        current_player = self.players[self.current_player_idx]
        opponent_player = self.players[1 - self.current_player_idx]

        print(f"\n--- {current_player.name}'s Turn ---")
        print("Your primary board:")
        current_player.primary_board.display(hide_ships=False)
        print("\nYour tracking board (opponent's waters):")
        current_player.tracking_board.display(hide_ships=True) # Always hide opponent ships

        # Get coords and attack
        already_attacked = True
        while already_attacked:
            row, col = current_player.get_attack_coords()

            # Check if this spot was already hit on the tracking board
            if current_player.tracking_board.grid[row][col] != '~':
                print("You have already attacked this coordinate. Choose another.")
            else:
                already_attacked = False

        result, ship_hit = opponent_player.primary_board.receive_attack(row, col)

        if result == 'hit':
            print(f"HIT! You struck an enemy {ship_hit.name}!")
            current_player.tracking_board.grid[row][col] = 'X'
            if ship_hit.is_sunk():
                print(f"You sunk their {ship_hit.name}!")
        elif result == 'miss':
            print("MISS!")
            current_player.tracking_board.grid[row][col] = 'O'

    def play(self):
        """Starts and runs the main game loop."""
        self.setup()
        game_over = False
        while not game_over:
            self.play_turn()

            # Check for win condition
            opponent_player = self.players[1 - self.current_player_idx]
            if opponent_player.primary_board.all_ships_sunk():
                winner = self.players[self.current_player_idx]
                print(f"\n--- GAME OVER ---")
                print(f"{winner.name} has won the battle!")
                game_over = True
            else:
                input("Press Enter to continue to the next turn...")
                print("\n" * 50) # Clear screen for next player
                self.switch_player()