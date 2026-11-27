# 10-01-2026 | 27-11-2026


def tic_tac_toe(board):

    # vertical
    if board[0][0] == board[0][1] == board[0][2]:
        return f'{board[0][0]} wins'
    elif board[1][0] == board[1][1] == board[1][2]:
        return f'{board[1][0]} wins'
    elif board[2][0] == board[2][1] == board[2][2]:
        return f'{board[2][0]} wins'

    # Horizontal
    elif board[0][0] == board[1][0] == board[2][0]:
        return f'{board[0][0]} wins'
    elif board[0][1] == board[1][1] == board[2][1]:
        return f'{board[0][1]} wins'
    elif board[0][2] == board[1][2] == board[2][2]:
        return f'{board[0][2]} wins'

    # diagnol
    
    elif board[0][0] == board[1][1] == board[2][2]: # left top to right bot
        return f'{board[0][0]} wins'
    elif board[0][2] == board[1][1] == board[2][0]: # right top to left bo
        return f'{board[0][2]} wins'

    else:
        return "Draw"
