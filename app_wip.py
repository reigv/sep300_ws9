from flask import (Flask, request, jsonify, render_template, redirect, url_for, session)
from functools import wraps
import os

# dict
student_credentials = [
    {'id': 101, 'name': 'alice', 'gpa': 3.8, 'password': 'qwerty'}, 
    {'id': 102, 'name': 'bob'  , 'gpa': 3.6, 'password': 'qwerty'}
    ]

app = Flask(__name__)

# reqired by FLask to sign session cookies
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "classroom-demo-secret-change-me"
)

def login_required(func):
    # prevent Flask from losing the func name @wrap(func)
    def wrapper(*args, **kwargs):
        if 'student_credentials' not in session:
            return redirect(url_for('login'))

        return func(*args, **kwargs)

    return wrapper

@app.route('/login', methods= ['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')

@app.get("/")
def index():
    return redirect(url_for("students_page"))