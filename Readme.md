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
Project/
├── .vscode/                 # IDE workspace configurations
│   └── settings.json        # Python path resolution rules
├── __pycache__/             # Automatically generated Python bytecode caches
├── src_GA/                  # Frontend assets and game views
│   ├── GA.exe               # Game execution wrapper
│   ├── GA_Victory.html      # Victory condition screen layout
│   └── Gladiators_Arena.html # Core combat gameplay arena view
├── src_data/                # Core Python Flask backend logic
│   ├── app.py               # Application engine configuration & routing
│   ├── characters.py        # Gladiator class blueprints & attributes
│   └── combat.py            # Battle simulation turn mechanics
├── .gitignore               # Excludes key.env, bytecode caches, and local configurations
├── key.env                  # Private environment storage (Hidden from Git)
├── package-lock.json        # Frontend package manifest dependency locks
└── Readme.md                # Project documentation blueprint
⚙️ Installation & Setup
Download the Source Files
Download or extract the project files into your local working directory.

Configure Environment Variables
Create a key.env file in the project root directory:

Plaintext
FLASK_APP=src_data/app.py
FLASK_ENV=development
SECRET_KEY=your_secret_encryption_key_here
PYTHONPATH=src_data
Install Dependencies
Install the required server packages directly via pip:

Bash
python -m pip install flask python-dotenv
Launch the Arena Server
Run the Flask server script directly from the project root directory:

Bash
python src_data/app.py
Open your browser and navigate to http://127.0.0.1:5000/ to step into the arena!

🔗 Connecting Local Workspace to GitHub
If you need to link this local directory to your clean, fresh GitHub repository container, run the following sequence in your terminal from the root folder:

Bash
# 1. Initialize a blank local Git repository
git init

# 2. Stage all files (Git will check the final .gitignore and keep key.env hidden)
git add .

# 3. Create your first save point
git commit -m "Initial commit: Setup Gladiator Arena project architecture and secure documentation"

# 4. Link your local project to your new private GitHub container
git remote add origin [https://github.com/varaddongare-dev/Gladiator-s-Arena.git](https://github.com/varaddongare-dev/Gladiator-s-Arena.git)

# 5. Rename default branch to main and push it live
git branch -M main
git push -u origin main