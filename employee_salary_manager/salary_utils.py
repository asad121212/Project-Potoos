# ---------------------------------------------------
# This file contains helper functions for interacting 
# with the local Employee API (GET and POST requests).
# It converts JSON data to Employee objects and updates
# salaries back to the API after applying bonus.
# ---------------------------------------------------

import requests                     # For sending HTTP requests (GET, POST)
from employee_module import Employee  # Import the Employee class

# ---------------------------------------------------
# Function: fetch_employees
# Purpose:  Fetch all employees from API and convert them 
#           into a list of Employee objects.
# ---------------------------------------------------
def fetch_employees(api_base_url: str) :
    # Send GET request to API endpoint /employees
    r = requests.get(f"{api_base_url}/employees", timeout=5)

    # Raise exception if request failed (4xx/5xx errors)
    r.raise_for_status()

    # Convert API response (JSON) into Python dictionary
    data = r.json()

    # Create an empty list to hold Employee objects
    employees = []

    # Loop through the "employees" list inside JSON
    for e in data.get("employees", []):
        # Create Employee object from each dictionary
        employees.append(Employee(emp_id=e["id"], name=e["name"], salary=e["salary"]))

    # Return list of Employee objects
    return employees

# ---------------------------------------------------
# Function: post_salary_update
# Purpose:  Send updated salary + bonus back to API 
#           for a specific employee.
# ---------------------------------------------------
def post_salary_update(employee: Employee, api_base_url: str) :
    # Create request payload (new salary and bonus)
    payload = {
        "salary": employee.salary + employee.bonus,  # final salary
        "bonus": employee.bonus                      # bonus amount
    }

    # Send POST request to update employee record on API
    r = requests.post(
        f"{api_base_url}/employees/{employee.emp_id}/update",
        json=payload,      # send data in JSON format
        timeout=5          # max wait time 5 seconds
    )

    # Raise exception if update failed
    r.raise_for_status()

    # Return API response as dictionary
    return r.json()
