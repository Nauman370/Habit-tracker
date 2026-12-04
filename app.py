import csv
import datetime

csvFile="habit.csv"

def loadhabits():
    habits=[]
    try:
        with open(csvFile,"r")as file:
            reader=csv.DictReader(file)
            for row in reader:
                habits.append({


                    "habit":row ["habit"],
                    "streak": int(row["streak"]),
                    "lastDone":datetime.datetime.strptime(row["lastDone"],"%Y-%m-%d").date()                    
                })
    except FileNotFoundError:
        pass
    return habits

def savehabits(habits):
    with open(csvFile,'w',newline='') as file:
        savenames=["habit","streak","lastDone"]
        writer=csv.DictWriter(file,fieldnames=savenames)
        writer.writeheader()
        for habit in habits:
            writer.writerow({
                "habit":habit["habit"],
                "streak":habit["streak"],
                "lastDone":habit["lastDone"].strftime("%Y-%m-%d")


            })
def addhabits(habits):
    habit_name=input("Enter Your Habit")
    habits.append({
        "habit":habit_name,
        "streak":0,
        "lastDone":datetime.date.today()
    })
    savehabits(habits)
    print(f"Habit '{habit_name}' added")

def habitdone(habits):
    print("Select Habit to Complete")
    for i,habit in enumerate(habits):
        print(f"{i+1}.{habit['habit']}")
    choice=int(input("enter a Number"))- 1
    if 0 <= choice < len(habits):
        habits[choice]["streak"] += 1
        habits[choice]["lastDone"] = datetime.date.today()
        savehabits(habits)
        print(f"Habit '{habits[choice]['habit']}' completed!")
    else:
        print("Invalid choice")

def view_habits(habits):
    print("\nYour Habits:")
    for habit in habits:
        print(f"{habit['habit']}: {habit['streak']} days, last done: {habit['lastDone']}")

def main():
    habits = loadhabits()

    while True:
        print("\nHabit Tracker Menu")
        print("1. Add New Habit")
        print("2. Mark as Complete")
        print("3. View Habits")
        print("4. Quit")

        choice = input("Select one: ")
        if choice == "1":
            addhabits(habits)
        elif choice == "2":
            habitdone(habits)
        elif choice == "3":
            view_habits(habits)
        elif choice == "4":
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()