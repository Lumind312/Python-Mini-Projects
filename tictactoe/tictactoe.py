def drawBoard():
	'''
	Draws the provided tic-tac-toe board to the screen
	* param: board is the tic-tac-toe board that should be drawn
	'''
	# TODO: implement function
	pass

def initList():
	'''
	Fills list with characters starting at lower case a.
		If the list is size 3 then it will have characters a to c.
		If the list is size 5 then it will have characters a to e.
		If the list is size 26 then it will have characters a to z.

	* param: v the list to initialize
	* pre-condition: the list size will never be over 26
	'''
	# TODO: implement function
	pass

def convertPosition():
	'''
	Converts a character representing a cell to associated list index
	* param: the position to be converted to a list index
	* return: the integer index in the list, should be 0 to (list size - 1)
	'''
	# TODO: implement function
	pass


def validPlacement():
	'''
	Determine if a spot in board is available
	* param: board - the current tic-tac-toe board
	* param: position - is an index into list to check if available
	* return: true if position's state is available (not marked) AND is in bounds
	'''
	# TODO: implement function
	pass

def getPlay():
	'''
	Acquires a play from the user as to where to put her mark
		Utilizes convertPosition and validPlacement functions to convert the
		user input and then determine if the converted input is a valid play.
		Continues asking for a position until a valid position has been entered.
	* param: board - the current tic-tac-toe board
	* return: an integer index in board list of a chosen available board spot
	'''
	# TODO: implement function
	pass


def gameWon():
	'''
	Determine if the game has been won
		Winning conditions in tic-tac-toe require three marks from same
		player in a single row, column, or diagonal.
	* param: board - the current tic-tac-toe board
	* return: an integer index in board list of a chosen available board spot
	'''
	# TODO: implement function
	pass


def boardFull(gameBoard: list) -> bool:
	'''
	Determine if the board is full
	* param: board - the current tic-tac-toe board
	* return: true if and only if the board is full (no cell is available)
	'''
	# TODO: implement function
	pass

# Global constants for player representation
PLAYER1 = 0
PLAYER2 = 1

def __main__() -> None:
	# Variables that you may find useful to utilize
	gameBoard = ['','','','','','','','','']
	curPlay = int()
	whosTurn = PLAYER1		# Player 1 always goes first and is 'X'
	
	# TODO: Initialize board to empty state
   
	# TODO: Display empty board

	# TODO: Play until game is over

	# TODO: Get a play
    # TODO: Set the play on the board
    # TODO: Switch the turn to the other player
    # TODO: Output the updated board

	# TODO: Determine winner and output appropriate message
	pass