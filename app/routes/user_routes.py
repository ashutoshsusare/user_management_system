from flask import Blueprint, request, render_template, redirect, url_for, flash
from app.services.user_service import UserService
from app.utils.security import Security

user_bp = Blueprint('user_bp', __name__)

@user_bp.route('/')
def home():
    return "Welcome to User Management System!"

@user_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        UserService.create_user(username, email, password)
        flash("Registration successful!", "success")
        return redirect(url_for('user_bp.login'))
    return render_template('register.html')

@user_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = UserService.get_user_by_email(email)

        if user and Security.check_password(user.password_hash, password):
            flash("Login successful!", "success")
            return redirect(url_for('user_bp.home'))
        else:
            flash("Invalid credentials!", "danger")
    return render_template('login.html')
