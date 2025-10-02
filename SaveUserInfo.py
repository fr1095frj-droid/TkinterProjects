from tkinter import *

def submit():
    date = {'username': name_entry.get(),
    'age': age_entry.get(),
    'degree': degree_entry.get(),
    'job': job_entry.get()}

    for k in date:
        if date[k] == '':
            inform_lable.config(text='please fill all parts!')
            break
    else:
        inform_lable.config(text='Your information successfully stored!')

    with open('userInfo.txt', 'w') as file:
        for key, value in date.items():
            file.write(f'{key}: {value}\n')


window = Tk()
window.geometry('450x450')

frame = Frame(window, background='#a83260')
frame.pack()

name_lable = Label(frame, text="Name: ", font=("Times New Roman (Headings CS)", 20), bg='#a83260')
name_lable.grid(row=0, column=0)

name_entry = Entry(frame,font=("Times New Roman (Headings CS)", 20), bg='#a83260')
name_entry.grid(row=0, column=1)
name_entry.focus()
##
age_lable = Label(frame, text="Age: ", font=("Times New Roman (Headings CS)", 20), bg='#a83260')
age_lable.grid(row=1, column=0)

age_entry = Entry(frame,font=("Times New Roman (Headings CS)", 20), bg='#a83260')
age_entry.grid(row=1, column=1)
##
degree_lable = Label(frame, text="Degree: ", font=("Times New Roman (Headings CS)", 20), bg='#a83260')
degree_lable.grid(row=2, column=0)

degree_entry = Entry(frame,font=("Times New Roman (Headings CS)", 20), bg='#a83260')
degree_entry.grid(row=2, column=1)
##
job_lable = Label(frame, text="Occupation: ", font=("Times New Roman (Headings CS)", 20), bg='#a83260')
job_lable.grid(row=3, column=0)

job_entry = Entry(frame,font=("Times New Roman (Headings CS)", 20), bg='#a83260')
job_entry.grid(row=3, column=1)

Button(window, text="Submit",font=("Times New Roman (Headings CS)", 17), bg='white' , command=submit).pack()

inform_lable = Label(window, textvariable='', font=("Times New Roman (Headings CS)", 20), fg='orange')
inform_lable.pack()


window.mainloop()