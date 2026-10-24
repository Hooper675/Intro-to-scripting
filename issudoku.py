
def is_sudoku_valid(board):
    for box_row in range(0,9,3):
        for box_column in range(0,9,3):
            new_board = set()
            for row in range(box_row, box_row +3):
                for column in range(box_column, box_column +3):
                    new_board.add(board[row][column])
            if len(new_board) < 9:
                print("No")
                return
    print("Yes")

board = [input()for i in range(9)]
is_sudoku_valid(board)