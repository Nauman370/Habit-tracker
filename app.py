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
                    "lastDone":datetime.datetime.strptime(row["lastDone"],"%Y\%m\%d")                    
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
                "lastDone":habit["lastDone"].strftime("%Y\%m\%d")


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
    for i,habit in enumerate:
        print(f"{i+1}.{habit['habit']}")
    choice=int(input("enter a Number"))
    if choice>=0 and choice <len(habits):
        habits[choice] ["streak"]+=1
        habits[choice] ["lastDone"]=datetime.date.today()
        savehabits(habits)
        print(f"Habit  ")

