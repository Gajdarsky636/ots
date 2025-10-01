# Battleship - Main Game File
# Psycho Programmer

from battleship.game import Game

def main():
    """The main function to run the Battleship game."""
    print("==============================")
    print("    WELCOME TO BATTLESHIP     ")
    print("==============================")
    print(" A game by the Psycho Programmer")
    print("==============================")

    # You can customize player names here if you want
    player1_name = "Admiral 1"
    player2_name = "Admiral 2"

    game = Game(player1_name, player2_name)
    game.play()

if __name__ == "__main__":
    main()