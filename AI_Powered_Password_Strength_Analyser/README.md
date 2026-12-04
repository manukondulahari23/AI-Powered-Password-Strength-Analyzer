# AI Powered Password Strength Analyser

A beginner-friendly password strength analyser built with Python, Flask, HTML, CSS, JavaScript and SQLite.

## Features
- Checks password length and character variety.
- Gives a strength label and score.
- Displays practical suggestions to improve a password.
- Includes a show/hide password control.
- Uses SQLite to store only the analysis score and strength label for demonstration.
- Does **not** store the password itself.

## Privacy note
This is an educational project, not a professional password-auditing service. The password is sent from the browser to this local Flask app for analysis, but the app does not write it to the database or send it to an external AI service. Do not test passwords that you currently use for important accounts.

## Requirements
- Python 3.9 or newer
- pip

## Run locally

### 1. Open the project folder in VS Code

### 2. Create and activate a virtual environment

Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the app
```bash
python app.py
```

### 5. Open in your browser
Go to: http://127.0.0.1:5000

## Project structure
```text
AI_Powered_Password_Strength_Analyser/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
└── database/
    └── (created automatically when the app runs)
```

## Push to GitHub

Create an empty repository on GitHub, then run these commands from this project folder. Replace the URL with your own repository URL.

```bash
git init
git add .
git commit -m "Initial commit - Password Strength Analyser"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

## Future improvements
- Add a stronger password-estimation library such as zxcvbn.
- Add unit tests and accessibility improvements.
- Add an optional AI-generated explanation using only non-sensitive analysis metadata, never the password itself.
