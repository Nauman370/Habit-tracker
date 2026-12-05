import tkinter as tk
from app import loadhabits, savehabits
window=tk.Tk()
window.title("Life Tracker")
window.geometry("622x722")
habit_real=loadhabits()
quotes_1=tk.StringVar()
habit_scroll=tk.Scrollbar(window,orient="vertical")
habits_list_1=tk.Listbox(window,height=20,width=25,bg="grey",fg="brown",yscrollcommand=habit_scroll.set)
for h in habit_real:
    habit_row=f"{h['habit']} streak is {h['streak']} last time was {h['lastDone']}"
    habits_list_1.insert(tk.END,habit_row)

def add_habit_real():
    real_habit=add_habit.get().strip()
    if real_habit=="" or real_habit=="Enter your habit":
        return
    habits_list_1.insert(1,newhabit)
    habits_list_1.delete(1,newhabit)

quotes_1.set("Perseverance is failing 19 times and succeeding the 20th.")
title=tk.Label(window,text="This is a Habit Tracker",font=("Helectiva",22,"bold"))
title.pack(pady=20)
quotes=tk.Label(window,text="A small Quote for You",font=("times",16,"italic"))
quotes.pack(pady=25)
quote_s=tk.Label(window, textvariable=quotes_1,font=("times",12,"bold"))
quote_s.pack(padx=10,pady=12)
add_habit=tk.Entry(window,text="Add your habit",font=("Helectiva",16,"bold"))
add_habit.insert(0,"Enter your habit")
add_habit.pack(pady=12)
added_status=tk.StringVar()
added_status.set("")
def print_habit():
    global show_habit
    show_habit=add_habit.get()
    habits_list_1.insert(0,show_habit)
addhabit_button=tk.Button(window,text="Add your Habit",font=("helectiva",15,"bold"),command=add_habit_real,)
newhabit=add_habit_real()
addhabit_button.pack(pady=12)
habit_status=tk.Label(window,textvariable=added_status)
habit_status.pack(pady=12)
habits_list=tk.Label(window,text="Your Habits",font=("times",25,"italic"))
habits_list.pack(padx=32,pady=25)
habits_list_1.insert(1,newhabit)
habits_list_1.pack(pady=24)
window.mainloop()

