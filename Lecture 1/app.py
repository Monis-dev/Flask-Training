from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, timezone

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///task.db"

db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(300), nullable=False)
    dateCre = db.Column(db.DateTime, default=datetime.now(timezone.utc))
    
    def __repr__(self) -> str:
        return f"{self.id} - {self.title}"

@app.route("/home")
def home():
    tasks = Task.query.all()
    return render_template("home.html", task=tasks)

@app.route("/show")
def show():
    task = Task(title="my task")
    db.session.add(task)
    db.session.commit()
    print(task)
    return "On the show page"

if __name__ == "__main__":
    app.run(debug=True)