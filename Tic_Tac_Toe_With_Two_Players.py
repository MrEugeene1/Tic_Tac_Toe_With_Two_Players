# We are borrowing a tool called "randrange" from Python's "random" box.
# This tool helps us pick a random number, which the computer uses to choose its move.
# from random import  randrange

# This is the game board — think of it as a 3x3 grid (like a piece of paper with 9 boxes).
# Each number represents a square on the board (1 to 9).
# When someone plays on a square, the number gets replaced with "X" or "O".
my_Board = [
    [1, 2, 3],   # top row
    [4, 5, 6],   # middle row
    [7, 8, 9]    # bottom row
]

# This function draws the board on the screen in a nice looking way.
# It takes the board and prints it with lines and boxes around each square.
def display_Board(my_Board):
    print("+-------+-------+-------+")
    for row in my_Board:
        # Print a blank line above the number
        print("|       |       |       |")
        # Print the actual values in each square (could be a number, X, or O)
        print("|   " + str(row[0]) + "   |   " + str(row[1]) + "   |   " + str(row[2]) + "   |")
        # Print a blank line below the number
        print("|       |       |       |")
        # Print the bottom border of this row
        print("+-------+-------+-------+")




# This function asks the player to choose a square and places their "O" on it.
# It keeps asking until the player gives a valid answer.
def enter_Move(my_Board, sign):
		while True:
			# Ask the player to type a number between 1 and 9
			user_input = input("Enter the position (1-9) to place your move: ")
			try:
				# Try to convert what the player typed into a number
				user_input = int(user_input)
			except ValueError:
				# If the player typed letters instead of a number, tell them and ask again
				print("Invalid input. Please enter a number between 1 and 9.")
				continue
			if user_input >= 1 and user_input <= 9:
				# Convert the square number (1-9) into a row and column on the board
				row = (user_input - 1) // 3
				col = (user_input - 1) % 3
				if my_Board[row][col] not in ["X", "O"]:
					# If the square is free, place the player's "O" there
					my_Board[row][col] = sign
					# Show the updated board
					display_Board(my_Board)
					# Stop asking — the move was successful
					break
				else:
					# If the square is already taken, tell the player and ask again
					print("Position already taken. Please choose another position.")
			else:		print("Invalid input. Please enter a number between 1 and 9.")

# This function looks at the board and collects all squares that are still empty.
# It returns a list of those free squares so the computer knows where it can play.
def make_List_of_Free_Squares(my_Board):
	# Start with an empty list
	free_squares = []
	# Go through every row on the board
	for row in my_Board:
		# Go through every square in that row
		for cell in row:
			# If the square is not taken by X or O, it is still free
			if cell not in ["X", "O"]:
				# Add it to our list of free squares
				free_squares.append(cell)
	# Send the list back so other parts of the code can use it
	return free_squares

# This function makes the computer choose a random free square and place its "X" there.
# def draw_Move(my_Board):
#       # Get the list of all squares that are still free
#       free_squares = make_List_of_Free_Squares(my_Board)
#       # Pick a random position from that list
#       random_index = randrange(len(free_squares))
#       # Get the actual square number at that random position
#       chosen = free_squares[random_index]
#       # Convert the square number into a row and column on the board
#       row = (chosen - 1) // 3
#       col = (chosen - 1) % 3
#       # Place the computer's "X" on that square
#       my_Board[row][col] = "X"
#       # Show the updated board
#       display_Board(my_Board)

# This function checks if a player has won the game.
# "sign" is either "X" (computer) or "O" (player).
# It checks all 8 possible ways to win — 3 rows, 3 columns, and 2 diagonals.
def victory_for(my_Board, sign):
		# Check if the top row is all the same sign
		if my_Board[0][0] == sign and my_Board[0][1] == sign and my_Board[0][2] == sign:
			return True
		# Check if the middle row is all the same sign
		if my_Board[1][0] == sign and my_Board[1][1] == sign and my_Board[1][2] == sign:
			return True
		# Check if the bottom row is all the same sign
		if my_Board[2][0] == sign and my_Board[2][1] == sign and my_Board[2][2] == sign:
			return True
		# Check if the left column is all the same sign
		if my_Board[0][0] == sign and my_Board[1][0] == sign and my_Board[2][0] == sign:
			return True
		# Check if the middle column is all the same sign
		if my_Board[0][1] == sign and my_Board[1][1] == sign and my_Board[2][1] == sign:
			return True
		# Check if the right column is all the same sign
		if my_Board[0][2] == sign and my_Board[1][2] == sign and my_Board[2][2] == sign:
			return True
		# Check the diagonal from top-left to bottom-right
		if my_Board[0][0] == sign and my_Board[1][1] == sign and my_Board[2][2] == sign:
			return True
		# Check the diagonal from top-right to bottom-left
		if my_Board[0][2] == sign and my_Board[1][1] == sign and my_Board[2][0] == sign:
			return True
		# If none of the above matched, nobody has won yet
		return False

# -------------------------
# THE GAME STARTS HERE
# -------------------------

# Welcome the players
print("Welcome to the Tic Tac Toe Game")
print("Player 1 is X and Player 2 is O")
print("The board is as follows:")

# Show the empty board first
display_Board(my_Board)

# The computer always goes first and always picks the middle square (square 5)
# my_Board[1][1] = "X"
#
# Show the board with the computer's first move
# display_Board(my_Board)

# This is the main game loop — it keeps going until someone wins or it is a tie
while True:
      print("Player 1 your turn!")
      enter_Move(my_Board, "X")
      if victory_for(my_Board, "X"):
          print("Player 1 wins!")
          break
      if len(make_List_of_Free_Squares(my_Board)) == 0:
          print("Tie!")
          break

      print("Player 2 your turn!")
      enter_Move(my_Board, "O")
      if victory_for(my_Board, "O"):
          print("Player 2 wins!")
          break
      if len(make_List_of_Free_Squares(my_Board)) == 0:
          print("Tie!")
          break
