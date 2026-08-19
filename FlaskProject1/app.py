from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# 模拟的用户数据库
users = {
    'zxr': '123456'
}

@app.route('/')
def home():
    if 'username' in session:
        return f'Logged in as {session["username"]}'
    return 'You are not logged in'

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users and users[username] == password:
            session['username'] = username
            return redirect(url_for('home'))
        else:
            flash('Invalid username or password')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

@app.route('/admin')
def admin():
    if 'username' in session and session['username'] == 'zxr':
        return 'Welcome to the admin panel'
    return redirect(url_for('login'))

@app.route('/customers')
def customers():
    return 'Customers Page'

@app.route('/sales')
def sales():
    return 'Sales Page'

@app.route('/service')
def service():
    return 'Service Page'

if __name__ == '__main__':
    app.run(debug=True)