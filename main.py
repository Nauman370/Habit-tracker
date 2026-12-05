import tkinter as tk
import datetime
from PIL import Image, ImageTk, ImageOps
from app import loadhabits, savehabits

window = tk.Tk()
window.title("Life Tracker")
window.geometry("492x623")

habit_scroll = tk.Scrollbar(window, orient="vertical")
habits_list_1 = tk.Listbox(window, height=175, width=225, bg="grey", fg="brown", yscrollcommand=habit_scroll.set)

bkg = Image.open("images.png")
bg_canvas = tk.Canvas(window, highlightthickness=0)
bg_canvas.place(x=0, y=0, relheight=1, relwidth=1)

def resizeimg(event):
    if event.width > 0 and event.height > 0:
        fitimg = ImageOps.fit(bkg, (event.width, event.height), Image.Resampling.LANCZOS)
        kinterimg = ImageTk.PhotoImage(fitimg)
        bg_canvas.delete("all")
        bg_canvas.create_image(0, 0, image=kinterimg, anchor="nw")
        bg_canvas.image = kinterimg

bg_canvas.bind("<Configure>", resizeimg)

habit_real = loadhabits()
for h in habit_real:
    habit_row = (
        f"{h['habit']} streak is {h['streak']} last time it was completed on: {h['lastDone']}"
    )

def clearingcsv():
    habit_real.clear()
    savehabits(habit_real)
    for widgets in habit_box.winfo_children():
        widgets.destroy()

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
    add_habit.delete(0, tk.END)
    add_habit_to_box(newhabit)

def var():
    global var
    var = tk.IntVar()

habit_box = tk.LabelFrame(window, text="Lets Improve", width=250, height=125, padx=26, pady=15)
habit_button = tk.Checkbutton(habit_box, variable=var, onvalue=1, offvalue=0)
habit_button.config(bg="grey", fg="black", selectcolor="yellow", font=("Arial", 15), padx=8, pady=1)
habit_button.config(text="Are u winning?", width=15, height=3)
habit_button.pack()
habit_button.flash()

def reload_csv():
    global habit_real
    habit_real = loadhabits()
    for widget in habit_box.winfo_children():
        widget.destroy()
    for h in habit_real:
        add_habit_to_box(h)

def add_habit_to_box(habit_data):
    today_str = str(datetime.date.today())
    is_done_today = (str(habit_data["lastDone"]) == today_str and int(habit_data["streak"]) > 0)
    var = tk.IntVar(value=1 if is_done_today else 0)
    def update_streak():
        if var.get() == 1:
            habit_data["streak"] = int(habit_data["streak"]) + 1
        else:
            habit_data["streak"] = max(0, int(habit_data["streak"]) - 1)
        savehabits(habit_real)
        reload_csv()
    habit_row = (
        f"{habit_data['habit']} streak is {habit_data['streak']} last time it was completed on: {habit_data['lastDone']}"
    )
    var = tk.IntVar()
    check_button_new = tk.Checkbutton(habit_box, text=habit_row, variable=var, onvalue=1, offvalue=0, bg="purple", fg="black", selectcolor="yellow", font=("Arial", 15), command=update_streak, padx=8, pady=1)
    check_button_new.pack(anchor="w", fill="x")

for h in habit_real:
    add_habit_to_box(h)

add_habit = tk.Entry(window, font=("Helvetica", 16, "bold"))
add_habit.insert(0, "Add your habit")
add_habit.place(relx=0.5, rely=0.25, anchor="center")

quotes_1 = tk.StringVar()
quotes_1.set("Perseverance is failing 19 times and succeeding the 20th.")

title = tk.Label(window, text="This is a Habit Tracker", font=("Helvetica", 22, "bold"))
title.place(relx=0.5, rely=0.06, anchor="center")

quotes = tk.Label(window, text="A small Quote for You", font=("times", 16, "italic"))
quotes.place(relx=0.5, rely=0.13, anchor="center")

quote_s = tk.Label(window, textvariable=quotes_1, font=("times", 12, "bold"))
quote_s.place(relx=0.5, rely=0.18, anchor="center")

added_status = tk.StringVar()
added_status.set("")

clear_habit = tk.Button(window, text="click to clear the habits", font=("times", 12, "italic"), command=clearingcsv)
clear_habit.place(relx=0.5, rely=0.90, anchor="center")

def print_habit():
    global show_habit
    show_habit = add_habit.get()
    habits_list_1.insert(0, show_habit)

addhabit_button = tk.Button(window, text="Add your Habit", font=("Helvetica", 15, "bold"), command=add_habit_real)
habit_status = tk.Label(window, textvariable=added_status)

addhabit_button.place(relx=0.5, rely=0.33, anchor="center")
habit_status.place(relx=0.5, rely=0.39, anchor="center")

habits_list = tk.Label(window, text="Your Habits", font=("times", 25, "italic"))
habits_list.place(relx=0.5, rely=0.45, anchor="center")

habit_box.place(relx=0.5, rely=0.68, anchor="center")
window.mainloop()