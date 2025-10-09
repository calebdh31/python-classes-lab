class Game:
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None
        }

    def render(self):
        self.show_board()
        self.print_message()

    def play_game(self):
        print("Welcome to tic-tac-toe")
        while not self.winner and not self.tie:
            self.render()
            self.place_piece()
            self.check_for_winner()            
            self.check_for_tie()

            if not self.winner and not self.tie:
                self.switch_turn()

        self.render()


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
        if self.tie:
            print("game is a tie!")
        elif self.winner:
            print("winner!")
        else:
            print(f"It's player {self.turn}'s turn!")

    def place_piece(self):
        print("place a piece!")
        while True:
            place = input("Place Piece: ").lower().strip()

            if place not in self.board:
                print("not a valid move")
                continue
            if self.board[place] is not None:
                print("That spot is taken")
                continue

            self.board[place] = self.turn
            self.render()
            return

    def check_for_winner(self):
        LINES = [
            ('a1', 'b1', 'c1'),
            ('a2', 'b2', 'c2'),
            ('a3', 'b3', 'c3'),
            ('a1', 'a2', 'a3'),
            ('b1', 'b2', 'b3'),
            ('c1', 'c2', 'c3'),
            ('a1', 'b2', 'c3'),
            ('a3', 'b2', 'c1'),
        ]

        b = self.board

        def three(a, k, c):
            return b[a] and (b[a] == b[k] == b[c])

        for a, k, c in LINES:
            if three(a, k, c):
                self.winner = b[a]
                return

    def check_for_tie(self):
        if self.winner is None and all(value is not None for value in self.board.values()):
            self.tie = True

    def switch_turn(self):
        if self.turn == 'X':
            self.turn = 'O'
        else:
            self.turn = 'X'


game = Game()
game.play_game()
