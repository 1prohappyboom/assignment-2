"""
CS 1430 Assignment 2: The Cost of College

All of your Python for this assignment goes in this file.
The student guide explains what to build. Run check.py to test your work.
"""

# ---- CONSTANTS: do not change ----
SEMESTERS_PER_YEAR = 2
MONTHS_PER_YEAR = 9
CLASS_DAYS_PER_SEMESTER = 75
CS1430_CREDITS = 3
CS1430_MEETINGS_PER_SEMESTER = 45


# ---- FUNCTIONS: replace each return 0 ----

def cost_per_semester(annual_cost):
    
    cost_per_semester = annual_cost / SEMESTERS_PER_YEAR
    return cost_per_semester


def cost_per_month(annual_cost):
    
    cost_per_month = annual_cost / MONTHS_PER_YEAR
    return cost_per_month


def cost_per_day(annual_cost):
    
    cost_per_day=annual_cost / (SEMESTERS_PER_YEAR * CLASS_DAYS_PER_SEMESTER)
    return cost_per_day


def cost_per_credit(annual_cost, credits):
    
    cost_per_credit = annual_cost / SEMESTERS_PER_YEAR / credits
    return cost_per_credit


def cost_per_class(annual_cost, credits):
    
    cost_per_class = annual_cost / SEMESTERS_PER_YEAR / CS1430_MEETINGS_PER_SEMESTER
    return cost_per_class


# ---- PROGRAM ----

def main():
    
    total_cost = float(input("Enter the total cost for one year: "))
    credits = float(input("Enter the number of credits for this semester: "))
    while True:
        # Show your menu here.
        print ("Menu:")
        print ("1. Cost per semester")
        print ("2. Cost per month")
        print ("3. Cost per day")
        print ("4. Cost per credit")
        print ("5. Cost per CS1340 class")
        print ("6. Cost per skipped class")
        print ("Q. Quit")
        choice = input("Choose an option: ")

        if choice == "Q" or choice == "q":
            print("Thank you for running the numbers!")
            break
        elif choice == "1":
            print("Cost per semester: ", cost_per_semester(total_cost))
        elif choice == "2":
            print("Cost per month: ", cost_per_month(total_cost))
        elif choice == "3":
            print("Cost per day: ", cost_per_day(total_cost))
        elif choice == "4":
            print("Cost per credit: ", cost_per_credit(total_cost, credits))
        elif choice == "5":
            print("Cost per CS1340 class: ", cost_per_class(total_cost, CS1430_CREDITS))
        elif choice =="6":
            print("cost per skipped class: ", cost_per_class(total_cost, credits))

        # Add a branch for each menu option here.


# ---- LAUNCH: do not change ----
if __name__ == "__main__":
    main()
