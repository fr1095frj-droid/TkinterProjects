from tkinter import *

def press_button(row, column):
    global player, buttons, winner

    buttons[row][column].config(text=player)



    win= winner()
    space = check_space()
    if not win and space:
        player = turn()
    elif win and space:
        winer = player
        winner_lable.config(text=f'winner is {winer}')
    elif win and not space:
        winner_lable.config(text='It is a tie')


    if win:
        for i in range(3):
            for j in range(3):
                buttons[i][j].config(stat=DISABLED)

i = 0
def turn():
    global i
    players = ['X', 'O']
    if i % 2 == 0:
        player = players[0]
    else:
        player = players[1]
    i += 1
    turn_lable.config(text=f'turn: {player}')
    return player


def winner():


    if buttons[0][0]['text'] == buttons[0][1]['text'] == buttons[0][2]['text'] != '':
       buttons[0][0].config(bg='blue')
       buttons[0][1].config(bg='blue')
       buttons[0][2].config(bg='blue')

       return True

    elif buttons[1][0]['text'] == buttons[1][1]['text'] == buttons[1][2]['text'] != '':
        buttons[1][0].config(bg='blue')
        buttons[1][1].config(bg='blue')
        buttons[1][2].config(bg='blue')
        return True

    elif buttons[2][0]['text'] == buttons[2][1]['text'] == buttons[2][2]['text'] != '':
        buttons[2][0].config(bg='blue')
        buttons[2][1].config(bg='blue')
        buttons[2][2].config(bg='blue')
        return True

    elif buttons[0][0]['text'] == buttons[1][0]['text'] == buttons[2][0]['text'] != '':
        buttons[0][0].config(bg='blue')
        buttons[1][0].config(bg='blue')
        buttons[2][0].config(bg='blue')
        return True

    elif buttons[0][1]['text'] == buttons[1][1]['text'] == buttons[2][1]['text'] != '':
        buttons[0][1].config(bg='blue')
        buttons[1][1].config(bg='blue')
        buttons[2][1].config(bg='blue')
        return True

    elif buttons[0][2]['text'] == buttons[1][2]['text'] == buttons[2][2]['text'] != '':
        buttons[0][2].config(bg='blue')
        buttons[1][2].config(bg='blue')
        buttons[2][2].config(bg='blue')
        return True

    elif buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != '':
        buttons[0][0].config(bg='blue')
        buttons[1][1].config(bg='blue')
        buttons[2][2].config(bg='blue')
        return True

    elif buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != '':
        buttons[0][2].config(bg='blue')
        buttons[1][1].config(bg='blue')
        buttons[2][0].config(bg='blue')
        return True

    return False

def reset():
    for row in range(3):
        for column in range(3):
            buttons[row][column] = Button(frame, text='', font=('Arial', 20),
                                          bg='white', width=2,
                                          command=lambda i=row, j=column: press_button(i, j))
            buttons[row][column].grid(row=row, column=column)


def check_space():
    for row in range(3):
        for column in range(3):
            if buttons[row][column]['text'] == '':
                return True
    return False

buttons = [[0, 0, 0],
           [0, 0, 0],
           [0, 0, 0]]

window = Tk()
window.title('Tic Tak Toe')



turn_lable = Label(window, text='', font=('Arial', 18), bg='white')
turn_lable.pack()

reset_button = Button(window, text='reset', font=("Arial", 14), width=4,
                      command= reset)
reset_button.pack()

frame = Frame(window)
frame.pack(padx=50, pady=50)
#######


player = turn()

for row in range(3):
    for column in range(3):
        buttons[row][column] = Button(frame, text='', font=('Arial', 20),
                                   bg='white', width=2,
                                   command=lambda i=row, j=column: press_button(i, j))
        buttons[row][column].grid(row=row, column=column)




winner_lable = Label(window, text='', font=('Arial', 10), fg='blue')
winner_lable.pack()


window.mainloop()