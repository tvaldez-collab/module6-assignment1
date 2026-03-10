from tkinter import *
import datetime
root = Tk()
root.title("Age Calculator")
root.geometry("300x200")

def apple():
    birthdate = datetime.datetime(int(BirthYearVariable.get()), int(BirthMonthVariable.get()), int(BirthDayVariable.get()))
    age = datetime.datetime.now() - birthdate
    convertdays = int(age.days)
    convertyears = round(convertdays / 365, 2)
    Label(text = f"{NameVariable.get()} your age is {convertyears} years old.").grid(row = 6,column = 1)


lbs1 = Label(root, text="Your Name").grid(row = 1,column = 1)
lbs2 = Label(root, text="Your Birth Year").grid(row = 2,column = 1)
lbs3 = Label(root, text="Your Birth Month").grid(row = 3,column = 1)
lbs4 = Label(root, text="Your Birth Day").grid(row = 4,column = 1)

NameVariable = StringVar()
BirthYearVariable = StringVar()
BirthMonthVariable = StringVar()
BirthDayVariable = StringVar()

EntryName = Entry(root, textvariable = NameVariable).grid(row = 1,column = 2)
EntryYear = Entry(root, textvariable = BirthYearVariable).grid(row = 2,column = 2)
EntryMonth = Entry(root, textvariable = BirthMonthVariable).grid(row = 3,column = 2)
EntryDay = Entry(root, textvariable = BirthDayVariable).grid(row = 4,column = 2)

button1 = Button(root, text = "Calculate Age", command = apple).grid(row = 5,column = 1)


root.mainloop()