# ---------------------------------------------------
# This file defines the Employee class.
# Each Employee object stores details like:
#   - emp_id (unique employee id)
#   - name (employee's name)
#   - salary (base salary)
#   - bonus (extra money given)
#
# The class also provides a method to apply a bonus
# percentage to the salary and calculate the final salary.
# ---------------------------------------------------

class Employee:
    def __init__(self, emp_id: int, name: str, salary: float):
        # Unique ID of the employee
        self.emp_id = emp_id

        # Name of the employee (e.g., "Alice")
        self.name = name

        # Base salary (converted to float for calculations)
        self.salary = float(salary)

        # Bonus amount (default = 0.0 until applied)
        self.bonus = 0.0

    def apply_bonus(self, percentage: float):
        """
        Apply bonus % to current salary.
        Stores the bonus in self.bonus and returns final salary.
        
        Example:
        Salary = 30000, percentage = 10
        Bonus = 3000
        Final Salary = 33000
        """
        # Calculate bonus as percentage of base salary
        self.bonus = self.salary * (percentage / 100.0)

        # Return salary + bonus
        return self.salary + self.bonus
