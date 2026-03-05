#Author: Ivan Wu
#GitHub username: wuiv-osu
#Date: 11/22/2024
#Description: Portfolio Project, Fog of War Chess

class ChessVar:
    '''Class representing Fog of War variation of Chess. White will always start first
    How the functions work:
        def get_game_state(self):
            Call this to get game state.
        def make_move(self, move_from, move_to):
            Returns True if move is valid, False if not. Parameters will be chess notations ie: game.make_move('d2','d4')
        def display_board(self, perspective):
            Call this function to print out the board depending on perspective ie: game.display_board('audience')

        def get_board(self, perspective):
            --Not recommended for use--
            Call this to return a board with fog of war or no fog of war, depends on paramter
        def fog_of_war(self, board, color):
            --Not recommended for use--
            Returns a board with fog of war
        def convert_cords(self, coordinate):
            --Not recommended for use--
            Converts chess notations to x and y notations
        def valid_move(self, piece, from_row, from_col, to_row, to_col):
            --Not recommended for use--
            Checks if move location is in a valid list of coordinates returned by valid_move_helper
        def valid_move_helper(self, piece, from_row, from_col):
            --Not recommended for use--
            Returns a list of valid moves
    '''
    def __init__(self):
        '''Initializes turn, game state, and board. All data members are private'''
        self._turn = "White"
        self._game_state = "UNFINISHED"
        self._board = [ ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
                        ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
                        [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
                        [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
                        [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
                        [' ', ' ', ' ', ' ', ' ', ' ', ' ', ' '],
                        ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
                        ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R'] ]

    def get_game_state(self):
        '''Returns victor or if game is unfinished
        Returns:
            "UNFINISHED", "WHITE_WON", or "BLACK_WON"
        '''
        return self._game_state

    def get_board(self, perspective):
        '''Returns board from white, black, or audience depending on parameter
        Calls:
            fog_of_war: If perspective parameter is black or white, calls this function
        Args:
            perspective: determines if board will be given full perspective or fog of war board
        Returns:
            temp_board: board with white's, black's, or audience's perspective in a single line
        '''
        temp_board = []
        for row in self._board:
            temp_board.append(row[:])

        #Applies and calls fog of war to temp_board depending on which color is called
        if perspective == "white":
            temp_board = self.fog_of_war(temp_board, perspective)
        elif perspective == "black":
            temp_board = self.fog_of_war(temp_board, perspective)
        elif perspective != "audience":
            print('Not a valid perspective, choose "white", "black", or "audience"')
        return temp_board

    def display_board(self, perspective):
        '''Displays the board depending on perspective. Audience will have no fog of war while white and black will.
        Calls:
            get_board: Returns the board with fog of war to display_board
        Args:
            perspective: 'audience', 'white', or 'black'
        Returns:
            nothing: If perspective not white, black, or audience: error message will be printed from get_board (call from line 85)
                    and this function returns nothing
            print: Prints the chess board row by row
        '''
        display_board = self.get_board(perspective)
        if perspective not in ['white', 'black', 'audience']:
            return
        for row in display_board:
            print(row)

    def fog_of_war(self, board, color):
        '''Creates fog of war for get_board, display depends on black or white side and
            loads the visible values into a list. Iterate over board and marks other side's pieces as *
        Args:
            board: Current state of the board that has been copied into temp_board
            color: Will be 'black' or 'white'
        Returns:
            board: Returns board with fog of war, depending on color
        '''
        visible = []

        for row in range(8):
            for col in range(8):
                #If the piece corresponds with the color from parameter, the coordinates will be visible and added to 'visible' list
                piece = self._board[row][col]
                if piece == ' ':
                    continue
                if (color == "white" and piece.isupper()) or (color == "black" and piece.islower()):
                    visible.append((row, col))
                    moves = self.valid_move_helper(piece, row, col)
                    visible.extend(moves)

        #Iterates through board. If coordinate is not in visible list and isn't empty, it is an enemy piece and needs fog of war
        for row in range(8):
            for col in range(8):
                if (row, col) not in visible:
                    if self._board[row][col] != ' ':
                        board[row][col] = '*'
        return board


    def make_move(self, move_from, move_to):
        '''Converts coordinates, checks if a piece is valid to move, update the board once moved, check for game state
        Calls:
            convert_cords: Converts coordinates to x and y coordinates, ie: convert_cords('b3') returns (2,3)
            valid_move: Helper function, has the movement rule set for all the pieces
        Args:
            move_from: Coordinate where piece is
            move_to: Coordinate where piece is wanted to be placed
        Returns:
            True: Means the move is valid
            False: Means the move was not valid
        '''
        #Checks if one side won or not before making move
        if self._game_state in ["WHITE_WON", "BLACK_WON"]:
            return False

        #Convert coordinates
        from_row, from_col = self.convert_cords(move_from)
        to_row, to_col = self.convert_cords(move_to)

        #piece variable is now the 'move_from' coordinate
        piece = self._board[from_row][from_col]
        #If move_from coordinates is empty: not valid move
        if piece == ' ':
            return False
        #If current turn is white and piece is black piece: not valid move
        if self._turn == "White" and piece.islower():
            return False
        #If current turn is black and piece is white piece: not valid move
        if self._turn == "Black" and piece.isupper():
            return False
        #Calls valid_move function. If piece does not follow movement rules: not valid move
        if self.valid_move(piece, from_row, from_col, to_row, to_col) == False:
            return False

        self._board[to_row][to_col] = piece
        self._board[from_row][from_col] = " "

        king = True
        #Check if black king is on board
        for row in self._board:
            if 'k' in row:
                king = True
                break
            if 'k' not in row:
                king = False
        if king == False:
            self._game_state = 'WHITE_WON'

        #Checks if white king is on board
        for row in self._board:
            if 'K' in row:
                king = True
                break
            if 'K' not in row:
                king = False
        if king == False:
            self._game_state = 'BLACK_WON'
        #Changes turn to other side
        if self._turn == "White":
            self._turn = "Black"
        elif self._turn == "Black":
            self._turn = "White"
        return True

    def convert_cords(self, coordinate):
        '''Takes given coordinates and converts them into 2 values. Using dictionary for x coordinate with the letter as a key.
        Args:
            coordinate: Chess coordinate, aka "b3"
        Return:
            xcord: Where the piece is on the x-axis
            ycord: Where the piece is on the y-axis
        '''
        #Dictionary to convert x-axis letter to number
        y_num = {'a':0, 'b':1, 'c':2, 'd':3, 'e':4, 'f':5, 'g':6, 'h':7}

        xcord = 8 - int(coordinate[1])
        ycord = y_num[coordinate[0]]
        return xcord, ycord

    def valid_move(self, piece, from_row, from_col, to_row, to_col):
        '''Checks if the move is valid for every piece. Calls helper function.
            If values returned from helper function do not coincide with to_row and to_col: not a valid coordinate to move to
        Calls:
            valid_move_helper: Holds all the code for the piece movement rule set
        Args:
            piece: Which piece on the board
            from_row: x coordinate for where piece is
            from_col: y coordinate for where piece is
            to_row: x coordinate for where piece wants to move
            to_col: y coordinate for where piece wants to move
        Returns:
            True: If to_row and to_col are in the returned set from helper function, the move is valid
            False: if to_row and to_col are not in the returned set, not a valid move
        '''
        valid_moves = self.valid_move_helper(piece, from_row, from_col)
        if (to_row, to_col) in valid_moves:
            return True
        else:
            return False

    def valid_move_helper(self, piece, from_row, from_col):
        '''Helper function for valid_move. Runs the logic to check for valid moves and captures. Add valid moves to a set and returns it.
        Variable names:
            cx, cy: Capture/Change in x and y; added to from_row and from_col to get new x and y coordinates
            nx, ny: New x and y coordinates, if new (x,y) is valid, added to 'moves' set
        Args:
            piece: Which piece on the board
            from_row: x coordinate for where piece is
            from_col: y coordinate for where piece is
        Returns:
            moves: A set that contains the valid positions the piece can go to.
        '''
        moves = set()
        #Pawn (Capture and vision diagonal by one square, moves 2 squares on first move, moves one square any move)
        if piece.lower() == 'p':
            if piece.isupper():
                direction = -1  #If piece is white, move up
            else:
                direction = 1   #If piece is black, move down
            #Move forward one square
            if 0 <= from_row + direction < 8 and self._board[from_row + direction][from_col] == ' ':
                moves.add((from_row + direction, from_col))
            #Move forward 2 squares if it is first move
            if (from_row == 6 and piece.isupper()) or (from_row == 1 and piece.islower()):
                if self._board[from_row + direction][from_col] == ' ' and self._board[from_row + 2 * direction][
                    from_col] == ' ':
                    moves.add((from_row + 2 * direction, from_col))
            #Capture diagonally
            for cy in [-1, 1]:
                nx, ny = from_row + direction, from_col + cy
                if 0 <= nx < 8 and 0 <= ny < 8:
                    end_point = self._board[nx][ny]
                    if end_point != ' ':
                        if end_point.islower() != piece.islower():
                            moves.add((nx, ny))
        #Rook and Queen (horizontal and vertical moves/vision)
        elif piece.lower() in {'r', 'q'}:
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            #Iterate each direction: left, right, up, down
            for cx, cy in directions:
                nx, ny = from_row, from_col
                while True:
                    #Iterate through the valid squares one at a time and adds them to 'moves' set
                    nx, ny = nx + cx, ny + cy
                    if 0 <= nx < 8 and 0 <= ny < 8:     #Ensures the piece stays in the board
                        if self._board[nx][ny] == ' ':
                            moves.add((nx, ny))
                        elif self._board[nx][ny].islower() != piece.islower():
                            moves.add((nx, ny))
                            break
                        else:
                            break
                    else:
                        break
        #Knight (horizontal or vertical 2 and then one square left or right respectively)
        elif piece.lower() == 'n':
            knight_moves = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]
            for cx, cy in knight_moves:
                #Iterates through valid coordinates
                nx, ny = from_row + cx, from_col + cy
                if 0 <= nx < 8 and 0 <= ny < 8:         #Ensures the piece stays in the board
                    if self._board[nx][ny] == ' ' or self._board[nx][ny].islower() != piece.islower():
                        moves.add((nx, ny))
        #Bishop and Queen (diagonal moves/vision)
        if piece.lower() in {'b', 'q'}:
            directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
            #Iterate each direction: Northwest, Southwest, Northeast, Southeast
            for cx, cy in directions:
                nx, ny = from_row, from_col
                while True:
                    #Iterate through valid squares one at a time and adds them to 'moves' set
                    nx, ny = nx + cx, ny + cy
                    if 0 <= nx < 8 and 0 <= ny < 8:
                        if self._board[nx][ny] == ' ':
                            moves.add((nx, ny))
                        elif self._board[nx][ny].islower() != piece.islower():
                            moves.add((nx, ny))
                            break
                        else:
                            break
                    else:
                        break
        #King (movement and vision in a square around it)
        elif piece.lower() == 'k':
            king_moves = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
            for cx, cy in king_moves:
                #Iterate each square around the king piece
                nx, ny = from_row + cx, from_col + cy
                if 0 <= nx < 8 and 0 <= ny < 8 and (
                        self._board[nx][ny] == ' ' or self._board[nx][ny].islower() != piece.islower()):
                    moves.add((nx, ny))
        return moves
