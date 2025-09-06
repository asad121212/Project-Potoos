# ---------------------------------------------------
# This is the main driver file for Employee Salary Manager.
# It:
#   1. Fetches employees from the local API
#   2. Applies a bonus to each employee's salary
#   3. Prints a salary report
#   4. Sends updated salary info back to API
# ---------------------------------------------------

from salary_utils import fetch_employees, post_salary_update  
# Import helper functions:
# - fetch_employees: to fetch all employees from API
# - post_salary_update: to update salaries back to API

# Base URL where our local Flask API is running
API_BASE = "http://127.0.0.1:5000"

# Bonus percentage to apply on each employee's salary
BONUS_PERCENT = 10.0  # 10% to match sample output

def main():
    # Step 1: Fetch all employees from API (returns list of Employee objects)
    employees = fetch_employees(API_BASE)

    # Step 2: Iterate over each employee
    for emp in employees:
        # Apply bonus and calculate final salary
        final_salary = emp.apply_bonus(BONUS_PERCENT)

        # Step 3: Print salary report line
        # Example output: Alice | Final Salary: 33000.0
        print(f"{emp.name} | Final Salary: {final_salary:.1f}")

        # Step 4: Send updated salary and bonus back to API
        post_salary_update(emp, API_BASE)

# Entry point of the program
if __name__ == "__main__":
    main()  # Run the main function
