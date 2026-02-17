🏦 Banking System Web App
A lightweight, secure banking application built with Flask and SQLite3. This system allows users to interact with their accounts through a clean web interface.

🌟 Key Features
Database Schema: Uses a structured schema.sql for reliable database initialization.

Asynchronous Interactions: Integrated script.js for handling frontend logic and API calls.

Modular Styling: Organized CSS structure within the static/css directory.

RESTful Design: Uses Flask's jsonify to handle data exchange between the server and the frontend.

📂 Project Structure
app.py: The heart of the application, containing all routes and logic.

database.db: The SQLite database file where all banking records are stored.

schema.sql: The SQL script used to define tables (e.g., users, transactions).

static/: Holds organized css and js assets.

templates/: Contains index.html, the primary entry point for the UI.

🛠️ Getting Started
# In your terminal/command prompt
sqlite3 database.db < schema.sql
1. Install Dependencies
Bash

pip install -r requirements.txt
2. Launch the App
Bash

python app.py
Open your browser and navigate to http://127.0.0.1:5000.

🔒 Security Note
This project is currently set up for development. If you plan to deploy this, ensure you implement:

Password Hashing (e.g., using Werkzeug).

Session Management for logged-in users.

Input Validation to prevent SQL injection.