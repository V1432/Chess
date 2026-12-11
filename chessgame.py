class Chess:
    def __init__(self):
        self.grid = [
            ["r", "n", "b", "q", "k", "b", "n", "r"],
            ["p", "p", "p", "p", "p", "p", "p", "p"],
            [".", ".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", ".", "."],
            [".", ".", ".", ".", ".", ".", ".", "."],
            ["P", "P", "P", "P", "P", "P", "P", "P"],
            ["R", "N", "B", "Q", "K", "B", "N", "R"]
        ]
        self.white = ["R", "N", "B", "Q", "K", "P"]
        self.black = ["r", "n", "b", "q", "k", "p"]
        self.player = "White"
        self.notations = {
            'a' : 0,
            'b' : 1,
            'c' : 2,
            'd' : 3,
            'e' : 4,
            'f' : 5,
            'g' : 6,
            'h' : 7
        }

    def board(self):
        for rows in self.grid:
            for piece in rows:
                print(piece, end = "  ")
            print()
    def moves(self):
        
        try:
            moveFrom = input(f"{self.player}'s Turn! Move Piece From: ")  # Suppose a1
            moveTo = input(f"{self.player}'s Turn! Move Piece To: ")  # Suppose a2
            rf = moveFrom[0]
            cf = 8 - int(moveFrom[1])

            rt = moveTo[0]
            ct = 8 - int(moveTo[1])

            piece = self.grid[cf][self.notations[rf]]
            if(self.player == 'White'):
                if self.grid[ct][self.notations[rt]] in self.white:
                    print("Can't occupy space! Invalid Move! ")
                    return
            else:
                if self.grid[ct][self.notations[rt]] in self.black:
                    print("Can't occupy space! Invalid Move! ")
                    return        
            if(self.grid[cf][self.notations[rf]] != '.'):
                self.grid[cf][self.notations[rf]] = '.'
                self.grid[ct][self.notations[rt]] = piece
            else:
                print('\ninvalid move! ')
                return

            if self.player == "White":
                self.player = "Black"
            else:
                self.player = "White"       
        except:
            print("Co-ordinates Exceeds")

game = Chess()
# game.board()
if __name__ == "__main__":
    print("""
1. Game is based on notations of Chess grid: (For example:- e2, e4, e7,e5,....)
2. Game will ask You "Move From" and "Move To" (For example:- Move from: e2, Move To: e4)
3. There is no checks for valid moves and checkmate/check for king or how the pieces will move. So, do not cheat.
""")
    while True:
        print("\nPrevious Turn: \n")
        game.board()
        play = input("Press (Enter) To Confirm / Type (q) To Quit: ")
        if play == 'q':
            break
        game.moves()
