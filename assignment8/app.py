# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'change_this_to_a_strong_secret_in_prod'  # for sessions / flash

@app.route('/')
def hello_world():
    return "Hello, Flask World! (Please go to /home)"

@app.route('/home')
def home():
    now = datetime.now()
    formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
    user_name = "Guest"
    return render_template('index.html', current_time=formatted_time, user_name=user_name)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/user/<username>')
def show_user_profile(username):
    return f'User: {username}'

@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f'Post ID: {post_id}'

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '').strip()

        errors = []
        if not username:
            errors.append('Username is required.')
        if not email:
            errors.append('Email is required.')
        if not password:
            errors.append('Password is required.')
        elif '@' not in email or '.' not in email:
            errors.append('Please enter a valid email address.')

        if errors:
            # flash errors and re-render form with existing values
            for err in errors:
                flash(err, 'error')
            return render_template('register.html', username=username, email=email)
        else:
            # In a real app save to DB; for the demo print & redirect
            print(f"New user registered: Username={username}, Email={email}, Password={password}")
            flash('Registration successful!', 'success')
            return redirect(url_for('registration_success', username=username))
    else:
        return render_template('register.html')

@app.route('/registration_success/<username>')
def registration_success(username):
    return render_template('success.html', username=username)

if __name__ == '__main__':
    app.run(debug=True)
