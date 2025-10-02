from tkinter import *
import datetime

def update():
    time = datetime.datetime.now().strftime("%I:%M:%S %p")
    clock.config(text=time)

    Day = datetime.datetime.now().strftime("%A")
    day.config(text=Day)

    Date = datetime.datetime.now().strftime("%B %d, %Y")
    date.config(text=Date)

    window.after(1000, update)

window = Tk()

clock = Label(window, text='', font=('Arial', 50), bg='black', fg='green')
clock.pack()

day = Label(window, text='', font=('Arial', 30))
day.pack()

date = Label(window, text='', font=('Arial', 25))
date.pack()


update()
window.mainloop()