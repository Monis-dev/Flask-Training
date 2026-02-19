from flask import Flask, render_template, session, redirect, url_for, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.secret_key = 'your_very_secret_key' 

USERNAME =  "monis"
PASSWORD = "123"

@app.route("/login", methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form['username']
        password = request.form['password']

        if username == USERNAME and password == PASSWORD:
            session['username'] = username
            session['logged_in'] = True
            return redirect(url_for('profile'))
        else:
            return "Invalid Credentials"

    return render_template("login.html")

@app.route('/profile')
def profile():
    if session.get('login_in'):
        return render_template("profile.html")
    else: 
        return redirect(url_for('login'))
    
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)