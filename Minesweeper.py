import random
from tkinter import *




def random_mine_chooser():
    bomb_list = []
    for x in range(5):
        i = random.randrange(5)
        j = random.randrange(5)
        while [i, j] in bomb_list:
            i = random.randrange(5)
            j = random.randrange(5)
        bomb_list.append([i, j])

    return bomb_list


def blank_space():
    blanck = 0
    for row in range(5):
        for column in range(5):
            if buttons[row][column]['text'] == '':
                blanck += 1
    if blanck > 5:
        return True

def reset():
    for row in range(5):
        for column in range(5):
            buttons[row][column] = Button(frame, text='', font=('Arial', 25), bg='white', width=3,
            disabledforeground='red',
            command=lambda i=row, j=column, m=mines: press_button(i, j, m))
            buttons[row][column].grid(row=row, column=column)


def press_button(i, j, bomb_list):

    if [i, j] in bomb_list:
        for x in range(5):
            x_i, x_j = bomb_list[x]
            buttons[x_i][x_j].config(text='💣', fg='red')

            for row in range(5):
                for column in range(5):
                    buttons[row][column].config(stat=DISABLED)

        sitUation_lable.config(text='game over')

    else:
        buttons[i][j].config(text='✅', fg='green')

    blank = blank_space()
    if not blank:
        sitUation_lable.config(text='you won')
        for row in range(5):
            for column in range(5):
                buttons[row][column].config(stat=DISABLED)

window = Tk()
window.title('mine sweeper')

Label(window, text='there are 4 mines be carefull!', font=('Arial', 15)).pack()



frame = Frame(window)
frame.pack(padx=25, pady=20)

buttons = [[0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0]]

mines = random_mine_chooser()

for row in range(5):
    for column in range(5):
        buttons[row][column] = Button(frame, text='', font=('Arial', 25), bg='white',width=3,
        disabledforeground='red',
        command= lambda i=row, j=column, m=mines: press_button(i, j, m))
        buttons[row][column].grid(row=row, column=column)


reset_button = Button(window, text='restart', font=('Arial', 20),
                      bg='gray', fg='blue', command=reset)
reset_button.pack()

sitUation_lable = Label(window, font=('Arial', 25), fg='black')
sitUation_lable.pack(pady=10)





window.mainloop()