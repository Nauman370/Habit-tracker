import tkinter as tk
window=tk.Tk()
window.title("Life Tracker")
window.geometry("622x722")
quotes_1=tk.StringVar()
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

def buttonclicked():
    print("habit added")
    added_status.set("habit added")
addhabit_button=tk.Button(window,text="Add your Habit",font=("helectiva",15,"bold"),command=buttonclicked,)
addhabit_button.pack(pady=12)
habit_status=tk.Label(window,textvariable=added_status)
habit_status.pack(pady=12)
window.mainloop()

