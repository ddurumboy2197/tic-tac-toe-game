class TicTacToe:
    def __init__(self):
        self.board = [' ' for _ in range(9)]

    def print_board(self):
        print(f'{self.board[0]} | {self.board[1]} | {self.board[2]}')
        print('---------')
        print(f'{self.board[3]} | {self.board[4]} | {self.board[5]}')
        print('---------')
        print(f'{self.board[6]} | {self.board[7]} | {self.board[8]}')

    def available_moves(self):
        return [i for i, x in enumerate(self.board) if x == ' ']

    def empty_cells(self):
        return ' ' in self.board

    def num_empty_cells(self):
        return self.board.count(' ')

    def make_move(self, letter, move):
        if self.board[move] == ' ':
            self.board[move] = letter
            return True
        return False

    def check_winner(self):
        win_conditions = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
        for condition in win_conditions:
            if self.board[condition[0]] == self.board[condition[1]] == self.board[condition[2]] != ' ':
                return self.board[condition[0]]
        if ' ' not in self.board:
            return 'Tie'
        return False

def main():
    game = TicTacToe()
    current_player = 'X'

    while True:
        game.print_board()
        move = input(f"Player {current_player}, enter your move (1-9): ")
        if move.isdigit() and 1 <= int(move) <= 9:
            move = int(move) - 1
            if game.make_move(current_player, move):
                result = game.check_winner()
                if result:
                    game.print_board()
                    if result == 'Tie':
                        print("It's a tie!")
                    else:
                        print(f"Player {result} wins!")
                    break
                current_player = 'O' if current_player == 'X' else 'X'
            else:
                print("Invalid move, try again.")
        else:
            print("Invalid input, try again.")

if __name__ == "__main__":
    main()
