from flask import Flask, redirect, render_template, request, session, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///task.db"
db = SQLAlchemy(app)

ADMIN_NAME = "monis"
ADMIN_PASSWORD = "123"
ADMIN_EMAIL = "monis@gmail.com"

app.secret_key = 'your_long_and_random_secret_key'

class User(db.Model):
    UID = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(45), nullable=False)
    password = db.Column(db.String(45), nullable=False)
    email = db.Column(db.String(45), nullable=False, unique=True)
    role = db.Column(db.String(15), nullable=False, default="user")

with app.app_context():
    db.create_all()


@app.route("/add_admin")
def add_admin():
    try:
        user = User(username=ADMIN_NAME, password=ADMIN_PASSWORD, email=ADMIN_EMAIL, role="admin")
        db.session.add(user)
        db.session.commit()
    except:
        print("Admin already in the database")
    return redirect(url_for('home'))


@app.route("/")
def home():
    return render_template("home.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signUp")
def signUp():
    return render_template("sign.html")

@app.route("/dashboard")
def dashboard():
    if "user_id" in session:
        return render_template("dashboard.html")
    else:
        return redirect(url_for("login"))

@app.route("/register", methods=["POST", "GET"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        email = request.form.get("email")
        try:
            user = User(username=username, password=password, email=email)
            db.session.add(user)
            db.session.commit()
            return redirect(url_for("login"))
        except Exception as e:
            db.session.rollback()
            print(f"Unable to add the user in Database: {e}")
            return redirect(url_for("signUp"))

@app.route("/logI" \
"|n", methods=["POST", "GET"])
def logIn():
    if request.method == "POST":
        password = request.form.get("password")
        email = request.form.get("email")

        user = User.query.filter_by(email=email).first()

        if user and user.password == password:
            session["user_id"] = user.UID
            session["username"] = user.username
            session["role"] = user.role
            return render_template("dashboard.html")
        else:
            print("Username or password is wrong")
            return redirect(url_for('login'))
        
    return render_template("login.html")


if __name__ == "__main__":
    app.run(debug=True)