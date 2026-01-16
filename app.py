from flask import Flask, render_template, redirect, url_for, request, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from models import db, User, URL
import string
import random
import validators

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dev-secret-key-12345'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

def generate_short_url(length=6):
    chars = string.ascii_letters + string.digits
    while True:
        short = ''.join(random.choice(chars) for _ in range(length))
        if not URL.query.filter_by(short_url=short).first():
            return short

@app.route('/')
def index():
    if current_user.is_authenticated:
        user_urls = URL.query.filter_by(user_id=current_user.id).order_by(URL.created_at.desc()).all()
        return render_template('index.html', urls=user_urls)
    return redirect(url_for('login'))

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if not (5 <= len(username) <= 9):
            flash('Username must be between 5 to 9 characters long', 'danger')
            return redirect(url_for('signup'))

        user_exists = User.query.filter_by(username=username).first()
        if user_exists:
            flash('This username already exists...', 'danger')
            return redirect(url_for('signup'))

        new_user = User(username=username, password=password) # In production use hashing
        db.session.add(new_user)
        db.session.commit()
        flash('Signup successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('signup.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and user.password == password: # In production use hashed comparison
            login_user(user)
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password', 'danger')
            
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

@app.route('/shorten', methods=['POST'])
@login_required
def shorten():
    original_url = request.form.get('original_url')
    
    if not validators.url(original_url):
        flash('Please enter a valid URL', 'danger')
        return redirect(url_for('index'))
    
    short_url = generate_short_url()
    new_url = URL(original_url=original_url, short_url=short_url, user_id=current_user.id)
    db.session.add(new_url)
    db.session.commit()
    
    flash('URL shortened successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/<short_url>')
def redirect_to_url(short_url):
    url_entry = URL.query.filter_by(short_url=short_url).first_or_404()
    return redirect(url_entry.original_url)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
