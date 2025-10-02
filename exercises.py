class Game():
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1' : None,
            'b1' : None,
            'c1' : None,
            'a2' : None,
            'b2' : None,
            'c2' : None,
            'a3' : None,
            'b3' : None,
            'c3' : None
        }
    def play_game(self):
        print("Welcome to tic-tac-toe")
        self.show_board()    
        self.place_piece()

    def show_board(self):
        b = self.board
        print(f"""
             A   B   C
        1)   {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
            -----------
        2)   {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
            -----------
        3)   {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)
    def print_message(self):
        if self.tie == True:
            print("game is a tie!")
        elif self.winner == True:
            print("winner!")
        else:
            print(f"It's player {self.turn}'s turn!")
    def render(self):
        print(self.board)
        print(self)
    def place_piece(self):
        print("place a piece!")
        while not self.winner:
            place = input("Place Piece: ")
            self.board[place] = 'X'
            print(self.board)
            self.show_board()
game = Game()
game.play_game()
