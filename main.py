from fastapi import FastAPI
from models import PasswordInput
import re

app = FastAPI( title="Password Strength Checker API",
    description="API to evaluate password strength and provide suggestions",
    version="1.0.0")

@app.get("/")
def greet():
    return {
    "message": "Password Strength Checker API is running 🚀",
    "docs": "http://127.0.0.1:8000/docs"
    }

@app.get("/info")
def info():
    return{
        "project": "Password Strength Checker",
        "tech": "FastAPI",
        "features": ["Validation", "Scoring", "Suggestions"]
    }

def check_strength(password: str):
    score = 0
    suggestions = []

    weak_patterns = ["123", "password", "qwerty"]

    if any(p in password.lower() for p in weak_patterns):
        suggestions.append("Avoid common patterns like '123' or 'password'")
        score -= 1

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Include a number")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        suggestions.append("Add special character")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    if strength == "Strong":
        suggestions = ["Your password is strong ✅"]    

    return {
    "password": password,
    "strength": strength,
    "score": score,
    "suggestions": suggestions,
    "is_secure": strength == "Strong"
    }

@app.post("/check-password")
def check_password(data: PasswordInput):
    return check_strength(data.password)