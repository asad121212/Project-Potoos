# Internship Assignment – Potoos

This repository contains solutions for the two case study tasks assigned:

1. **Employee Salary Manager** (Local API + OOP + JSON handling)  
2. **Weather Tracker** (External API integration + modular Python project)  

Both projects follow clean coding practices, modular design, and include setup instructions for easy execution.

-------------------------------------------------------------------------------------------------------------------

# 📝 Project 1 – Employee Salary Manager

## 📂 Structure
employee_salary_manager/
├── api.py              #Flask API acting as local database
├── main.py             #Client code to apply bonus and update salaries
├── employee_module.py  #Employee class
├── salary_utils.py     #Utility functions for API calls
├── employees.json      #Local JSON "database"
├── requirements.txt    #Dependencies

## 🚀 Features
- **Employee class** with `emp_id, name, salary, bonus`.
- Local **Flask API** to simulate a database.
- **GET request** → fetch all employees.  
- **POST request** → update salary + bonus of employee.  
- Prints a **salary report** after applying bonus.  
- Fully modular (class, utils, main).  

## ⚙️ Setup & Run
1. Navigate to folder:
   cd employee_salary_manager

2. Create venv:
    python -m venv venv
    source venv/bin/activate   # Linux/Mac
    venv\Scripts\activate      # Windows

3. Install dependencies:
    pip install -r requirements.txt

4. Start API server (Terminal 1):
    python api.py

5. Run client (Terminal 2):
    python main.py

## 📊 Example Output:
    Alice | Final Salary: 33000.0
    Bob   | Final Salary: 35200.0
    Charlie | Final Salary: 38500.0

-------------------------------------------------------------------------------------------------------------------

# 📝 Project 2 – Weather Tracker

## 📂 Structure
weather_tracker/
├── main.py              # Input cities + display report
├── weather_module.py    # Weather class
├── weather_utils.py     # Fetch weather from WeatherAPI
├── requirements.txt     # Dependencies
├── .env.example         # Example file for API key

## 🚀 Features
- Accepts multiple city inputs.
- Fetches real-time weather from WeatherAPI.com
- Stores each city’s weather in a Weather object.
- Prints a formatted report.
- Securely uses .env for API key.

## ⚙️ Setup & Run
1. Navigate to Folder:
    cd weather_tracker

2. Create venv:
    python -m venv venv
    source venv/bin/activate   # Linux/Mac
    venv\Scripts\activate      # Windows

3. Install dependencies:
    pip install -r requirements.txt

4. Get a free API key from WeatherAPI.com

5. Create .env file (based on .env.example):
    WEATHER_API_KEY=your_api_key_here

6. Run program:
    python main.py

## 📊 Example Output:
    Enter city names (type 'done' to finish):
    City: Chennai
    City: Mumbai
    City: done

    Weather Report:
-------------------------------------------------------------------------------------------------------------------
    Chennai: Temp = 33.0°C, Condition = Partly cloudy, Humidity = 70%, Wind = 15.0 km/h, Last Updated = 2025-09-06 17:00
-------------------------------------------------------------------------------------------------------------------
    Mumbai: Temp = 30.0°C, Condition = Sunny, Humidity = 65%, Wind = 10.0 km/h, Last Updated = 2025-09-06 17:10
-------------------------------------------------------------------------------------------------------------------

📌 General Notes
- Both projects are designed to run inside a Python virtual environment (venv).
- For Weather Tracker, make sure .env is created with your own API key.
- .env is kept private; only .env.example is included for reference.
- Code is modular, commented, and easy to extend.
