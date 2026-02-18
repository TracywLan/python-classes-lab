# print('Welcome to Tic-tac-toe!')

#display board

#Which players turn

#prompt for input
# print(input('Enter a valid move (example: A1)'))

# after input, present updated board, current turn, ask enter move from other player

# print('You won!)


class Game():
    def __init__(self):
        self.turn = 'X'
        self.tie = False
        self.winner = None
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None
        }
    
    def play_game(self):
        print('Welcome to Tic-tac-toe!')
        print("Shall we play a game?")
        while self.winner is None and not self.tie:
            self.render()
            self.get_move()
            self.check_for_winner()
            self.check_for_tie()
            
            if self.winner is None and not self.tie:
                self.switch_turn()
        self.render()
        self.play_again()
    
    #render
    def render(self):
        self.print_board()
        self.print_message()
        
        
    def print_board(self):
        b = self.board
        print(f"""
                A   B   C
            1)  {b['a1'] or ' '} | {b['b1'] or ' '} | {b['c1'] or ' '}
                ----------
            2)  {b['a2'] or ' '} | {b['b2'] or ' '} | {b['c2'] or ' '}
                ----------
            3)  {b['a3'] or ' '} | {b['b3'] or ' '} | {b['c3'] or ' '}
        """)

    def print_message(self):
        if self.tie:
            print('Tie game!')
        elif self.winner:
            print(f'{self.winner} wins the game!')
        else:
            print(f"It's player {self.turn}'s turn!")
            
    
        
    def get_move(self):
        valid_moves = ['a1','a2','a3','b1','b2','b3','c1','c2','c3']
        while True:
            move = input('Enter a valid move (example: A1): ').lower()
            print(move)
            if move in valid_moves and self.board[move] is None:
                self.board[move] = self.turn
                return True
            else:
                print('Please enter a valid input')


    def switch_turn(self):
        if self.turn == 'X':
            self.turn = 'O'
        else:
            self.turn = 'X'
        
    def check_for_winner(self):
        b = self.board
        winning_lines = [
            # rows
            ['a1', 'b1', 'c1'],
            ['a2', 'b2', 'c2'],
            ['a3', 'b3', 'c3'],
            # columns
            ['a1', 'a2', 'a3'],
            ['b1', 'b2', 'b3'],
            ['c1', 'c2', 'c3'],
            # diagonals
            ['a1', 'b2', 'c3'],
            ['c1', 'b2', 'a3'],
        ]
        
        for line in winning_lines:
            m1, m2, m3 = b[line[0]], b[line[1]],b[line[2]]
            if m1 is not None and m1 == m2 == m3:
                self.winner = m1
                return True
        return False
    
    def check_for_tie(self):
        # if winner is True, not tie
        if self.winner:
            return False
        
        if all(space is not None for space in self.board.values()):
            self.tie = True
            return True
        return False
    
    def play_again(self):
        choice = input('Play Again? (Y/N): ').lower()
        
        if choice == 'y':
            self.turn = 'X'
            self.tie = False
            self.winner = None
            self.board = {
                'a1': None, 'b1': None, 'c1': None,
                'a2': None, 'b2': None, 'c2': None,
                'a3': None, 'b3': None, 'c3': None
            }
            self.play_game()
        else:
            print('Thanks for playing!')
        
game_instance = Game()
game_instance.play_game()

