import tkinter as tk
import datetime
from app import loadhabits, savehabits
from tkinter import filedialog

window=tk.Tk()
window.title("Life Tracker")
window.geometry("622x922")
habit_real=loadhabits()
habit_scroll=tk.Scrollbar(window,orient="vertical")
habits_list_1=tk.Listbox(window,height=10,width=255,bg="grey",fg="brown",yscrollcommand=habit_scroll.set)
for h in habit_real:
  habit_row = (
      f"{h['habit']} streak is {h['streak']} last time was {h['lastDone']}"
  )
  habits_list_1.insert(tk.END, habit_row)
def clearingcsv():
    habit_real.clear()
    savehabits(habit_real)
    habits_list_1.delete(0,tk.END)
def add_habit_real():
    real_habit=add_habit.get().strip()
    if real_habit=="" or real_habit=="Enter your habit":
        return
    newhabit={

        "habit":real_habit,
        "streak":0,
        "lastDone":datetime.date.today()
    }
    habit_real.append(newhabit)
    savehabits(habit_real)
    habit_row=(
      f"{newhabit['habit']} streak is {newhabit['streak']} last time was"
      f" {newhabit['lastDone']}"
  )
    habits_list_1.insert(tk.END,real_habit)
    add_habit.delete(0,tk.END)
add_habit=tk.Entry(window,text="Add your habit",font=("Helectiva",16,"bold"))
add_habit.insert(0,"Enter your habit")
add_habit.pack(pady=12)
quotes_1=tk.StringVar()
quotes_1.set("Perseverance is failing 19 times and succeeding the 20th.")
title=tk.Label(window,text="This is a Habit Tracker",font=("Helectiva",22,"bold"))
title.pack(pady=20)
quotes=tk.Label(window,text="A small Quote for You",font=("times",16,"italic"))
quotes.pack(pady=25)
quote_s=tk.Label(window, textvariable=quotes_1,font=("times",12,"bold"))
quote_s.pack(padx=10,pady=12)

added_status=tk.StringVar()
added_status.set("")
clear_habit=tk.Button(window,text="click to clear the habits",font=("times",12,"italic"),command=clearingcsv,)
clear_habit.pack(pady=12)
def print_habit():
    global show_habit
    show_habit=add_habit.get()
    habits_list_1.insert(0,show_habit)
addhabit_button=tk.Button(window,text="Add your Habit",font=("helectiva",15,"bold"),command=add_habit_real,)
habit_status=tk.Label(window,textvariable=added_status)
addhabit_button.pack(pady=8)
habit_status.pack(pady=12)
habits_list=tk.Label(window,text="Your Habits",font=("times",25,"italic"))
habits_list.pack(padx=32,pady=25)
habits_list_1.pack(pady=28)
window.mainloop()

