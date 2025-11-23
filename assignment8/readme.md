🔥 Overview
This project is a simple Flask-based web application demonstrating all the major concepts taught in Module 19: FLASK, including:
Flask installation & setup
Basic routing
Serving HTML templates
Using the templates/ and static/ folders
Template inheritance
Registration form (GET + POST)
Flash messages
Redirects
Dynamic URLs
Adding images
Styling a Flask website
This project is fully functional and tested on macOS using a Python virtual environment.
📁 Project Structure
assignment11/
│
├── app.py
├── flask_venv/               # Virtual environment (optional in submission)
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── about.html
│   ├── register.html
│   └── success.html
│
└── static/
    ├── css/
    │   └── style.css
    └── images/
        └── flask_logo.png   
🚀 How to Run the Project
1. Create a virtual environment
python3 -m venv flask_venv
2. Activate the virtual environment
source flask_venv/bin/activate
3. Install Flask
pip install Flask
4. Run the Flask application
python app.py
Your application will run at:
👉 http://127.0.0.1:5000
