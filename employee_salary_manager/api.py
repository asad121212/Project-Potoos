# This file creates a simple local API using Flask.
# It works like a fake database server for employee data (stored in employees.json).
# Provides 2 endpoints:
#   - GET  /employees              → fetch all employees
#   - POST /employees/<id>/update  → update salary + bonus of an employee
# --------------------------

from flask import Flask, jsonify, request, abort  # Flask framework aur helper functions import
from pathlib import Path                         # File path handling ke liye
import json                                      # JSON data read/write ke liye

# Initialize Flask application
APP = Flask(__name__)  # Ek Flask app banate hain jisse endpoints define karenge

# Path to the local JSON file (our fake database)
DB_PATH = Path(__file__).parent / "employees.json"
# Ye path batata hai ki employees.json current folder me rakha hai

# --------------------------
# Helper functions to read and write employees.json
# --------------------------
def load_db():
    """Load all employee data from employees.json."""
    if not DB_PATH.exists():             # If file does not exist 
        return {"employees": []}         # return Empty employees list 
    with DB_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)              # File ko JSON dict me convert karke return karega

def save_db(data):
    """Save updated employee data back to employees.json."""
    with DB_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)     # Dict ko JSON file me likhta hai with proper formatting

# --------------------------
# API Endpoints
# --------------------------
@APP.get("/employees")                   # Define GET endpoint: /employees
def get_employees():
    """GET endpoint to return all employees as JSON."""
    return jsonify(load_db())             # load_db() ka data JSON format me return karta hai

@APP.post("/employees/<int:emp_id>/update")  # Define POST endpoint for updating employee data
def update_employee(emp_id):
    """
    POST endpoint to update a specific employee's salary & bonus.
    Example: POST /employees/1/update with JSON body:
        {
            "salary": 33000,
            "bonus": 3000
        }
    """
    data = load_db()                             # Saare employees load karo
    body = request.get_json(silent=True) or {}   # Request ka JSON body lo

    # Validate request JSON
    if "salary" not in body or "bonus" not in body:  # Agar salary aur bonus nahi mile
        abort(400, "Expected JSON with 'salary' and 'bonus'")  # 400 Bad Request error

    # Find the employee in our DB
    for emp in data["employees"]:
        if emp["id"] == emp_id:                      # Agar employee id match ho jaye
            emp["salary"] = float(body["salary"])    # Salary update karo
            emp["bonus"] = float(body["bonus"])      # Bonus update karo
            save_db(data)                            # Updated data file me save karo
            return jsonify({"ok": True, "employee": emp}), 200  # Success response

    # If employee not found
    abort(404, f"Employee {emp_id} not found")  # Agar id match nahi hoti → 404 error

# --------------------------
# Run server
# --------------------------
if __name__ == "__main__":
    # Start Flask app on localhost:5000
    APP.run(host="127.0.0.1", port=5000, debug=False)
    # Server start hoga: http://127.0.0.1:5000
