# ⚔️ Gladiator Arena

A dynamic, turn-based combat simulation web application built with a Python and Flask backend. Players can manage fighters, trigger arena battles, and experience full-stack game loop processing driven by interactive server-side routing.

---

## 🚀 Features

* **Turn-Based Combat Engine:** Handles dynamic combat calculations, damage scaling, and status updates through structured backend algorithms.
* **Flask Web Routing:** Clean API endpoints and view rendering managing game state transitions seamlessly.
* **Environment Configuration:** Secure credential and game configuration management utilizing `python-dotenv`.
* **Clean Project Architecture:** Follows a modular layout separating backend game logic from route management.

---

## 🛠️ Tech Stack

* **Language:** Python 3
* **Framework:** Flask
* **Environment Management:** Python-Dotenv
* **Source Control:** Git & GitHub

---

## 📂 Project Structure

```text
Gladiator-Arena/
├── .gitignore               # Excludes bytecode caches (__pycache__) and local keys
├── .env                     # Local private environment variables (Hidden from Git)
├── app.py                   # Main Flask server application configuration & routing
├── gladiator_logic.py       # Core Python algorithms for combat mechanics & stats
├── templates/               # HTML layout files for the front-end user interface
└── static/                  # Custom CSS stylesheets and game asset files



## ⚙️ Installation & Setup

1. **Download the Source Files**
   Download or extract the project files into your local directory.

2. **Configure Environment Variables**
   Create a `.env` file in the root directory:
   ```text
   FLASK_APP=app.py
   FLASK_ENV=development
   SECRET_KEY=your_secret_encryption_key_here
Install Dependencies
Install the required server packages directly via pip:

Bash
python -m pip install flask python-dotenv
Launch the Arena Server

Bash
python app.py
Open your browser and navigate to http://127.0.0.1:5000/ to step into the arena!


---

### How to Link This New Folder to GitHub

Since you haven't linked this local Gladiator folder to GitHub yet, open your terminal inside the Gladiator folder and run this exact sequence to initialize it and push it to your new repository:

```bash
# 1. Initialize a blank local Git repository
git init

# 2. Stage all your files (including the README and .gitignore)
git add .

# 3. Create your first save point
git commit -m "Initial commit: Setup Flask architecture and documentation"

# 4. Point your local folder to your new GitHub repository URL
git remote add origin https://github.com/varaddongare-dev/Gladiator-Arena.git

# 5. Rename your default branch to main and push it live
git branch -M main
git push -u origin main