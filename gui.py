import tkinter as tk
import datetime
from app import loadhabits, savehabits

window = tk.Tk()
window.title("Life Tracker")
window.geometry("622x922")

habit_real = loadhabits()

window.columnconfigure(0, minsize=100)
window.columnconfigure(1, weight=1)

habit_scroll = tk.Scrollbar(window, orient="vertical")
habits_list_1 = tk.Listbox(window, height=10, width=25, bg="grey", fg="brown", yscrollcommand=habit_scroll.set)
var=tk.IntVar()
for h in habit_real:
    habit_row = (
        f"{h['habit']} streak is {h['streak']} last time it was completed on: {h['lastDone']}"
    )
    habits_list_1.insert(tk.END, habit_row)
def clearingcsv():
    habit_real.clear()
    savehabits(habit_real)
    habits_list_1.delete(0, tk.END)

def add_habit_real():
    real_habit = add_habit.get().strip()
    if real_habit == "":
        return
    newhabit = {
        "habit": real_habit,
        "streak": 0,
        "lastDone": datetime.date.today()
    }
    habit_real.append(newhabit)
    savehabits(habit_real)
    habits_list_1.insert(tk.END, habit_row)
    add_habit.delete(0, tk.END)

add_habit = tk.Entry(window, text="Add your habit", font=("Helectiva", 16, "bold"))
add_habit.pack(padx=5, pady=6)

quotes_1 = tk.StringVar()
quotes_1.set("Perseverance is failing 19 times and succeeding the 20th.")

title = tk.Label(window, text="This is a Habit Tracker", font=("Helectiva", 22, "bold"))
title.pack(padx=2, pady=6)

quotes = tk.Label(window, text="A small Quote for You", font=("times", 16, "italic"))
quotes.pack(padx=3, pady=6)

quote_s = tk.Label(window, textvariable=quotes_1, font=("times", 12, "bold"))
quote_s.pack(padx=4, pady=6)

added_status = tk.StringVar()
added_status.set("")

clear_habit = tk.Button(window, text="click to clear the habits", font=("times", 12, "italic"), command=clearingcsv)
clear_habit.pack(padx=6, pady=8)

def print_habit():
    global show_habit
    show_habit = add_habit.get()
    habits_list_1.insert(0, show_habit)

addhabit_button = tk.Button(window, text="Add your Habit", font=("helectiva", 15, "bold"), command=add_habit_real)
habit_status = tk.Label(window, textvariable=added_status)

addhabit_button.pack(padx=5, pady=6)
habit_status.pack(padx=5, pady=1)
habit_button=tk.Checkbutton(window,text="Complete your habit",variable=var,onvalue=1,offvalue=0,)
habit_button.config(bg="purple",fg="black",selectcolor="yellow",font=("Arial",15),padx=8,pady=1)
habit_button.config(bitmap="error",width=20,height=10)
habit_button.pack(padx=40,pady=40)
habit_button.flash()

habits_list = tk.Label(window, text="Your Habits", font=("times", 25, "italic"))
habits_list.pack(padx=7, pady=1,)
habits_list_1.pack(padx=8,pady=1)

window.mainloop()
