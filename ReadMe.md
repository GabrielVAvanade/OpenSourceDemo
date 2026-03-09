# OrangeHRM Automation Tests with Playwright + Python

This project demonstrates automated end-to-end tests for the OrangeHRM demo application using:

- Playwright
- Python
- Pytest
- Allure Reports
- Page Object Model (POM)

The goal of this project is to showcase modern QA Automation practices including clean architecture, environment configuration, and rich test reporting.

---

# Application Under Test

https://opensource-demo.orangehrmlive.com/

Demo credentials provided by the application:

Username:

Admin

Password:

admin123

---

# Tech Stack

- Python
- Playwright
- Pytest
- Allure Report
- dotenv
- Page Object Model

---

# Project Structure
opensource-demo/
│
├── pages
│ ├── login_page.py
│ └── dashboard_page.py
│
├── tests
│ └── test_login.py
│
├── utils
│ └── env_loader.py
│
├── screenshots
├── videos
├── allure-results
│
├── requirements.txt
├── pytest.ini
├── .env
└── README.md

---

# Test Scenarios Implemented

### Valid Login
Validates successful authentication and navigation to the dashboard.

### Invalid Password
Validates the error message when incorrect credentials are provided.

Expected message:
Invalid credentials

---

# Installation

Clone the repository:


git clone https://github.com/GabrielVAvanade/OpenSourceDemo.git

cd OpenSourceDemo


Create virtual environment:


python -m venv .venv


Activate environment:

Windows:


.venv\Scripts\activate


Install dependencies:


pip install -r requirements.txt


Install Playwright browsers:


python -m playwright install


---

# Environment Variables

Create a `.env` file:


BASE_URL=https://opensource-demo.orangehrmlive.com/web/index.php/auth/login

ORANGE_USERNAME=Admin
ORANGE_PASSWORD=admin123
HEADLESS=false


---

# Running Tests

Execute tests with Allure results generation:


pytest --alluredir=allure-results


---

# Opening Allure Report

If Allure is installed locally:


allure serve allure-results


Example path used in this project:


C:\Users\gabriel.v.alves\tools\allure\allure-2.37.0\bin\allure.bat serve allure-results


---

# Features Demonstrated

- Playwright automation
- Page Object Model architecture
- Environment variables with dotenv
- Video recording of test execution
- Screenshot capture on failure
- Allure reporting
- Clean repository structure

---

# Author

Gabriel Alves  
QA Automation Engineer  

GitHub:  
https://github.com/GabrielVAvanade

# Improving Projects