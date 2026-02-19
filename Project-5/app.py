from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///management.db"

db = SQLAlchemy(app)

data = [
    {"id": 1, "product_name": "pencil", "quantity": 12, "price": 5},
    {"id": 2, "product_name": "pen", "quantity": 42, "price": 5},
    {"id": 3, "product_name": "book", "quantity": 22, "price": 225},
    {"id": 4, "product_name": "marker", "quantity": 5, "price": 5},
    {"id": 5, "product_name": "mechanical pencil", "quantity": 3, "price": 555},
    {"id": 6, "product_name": "diary", "quantity": 12, "price": 105},
]

class IMS(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    product_name = db.Column(db.String(20))
    quantity = db.Column(db.Integer)
    price  = db.Column(db.Integer)

with app.app_context():
    db.create_all()
    if IMS.query.count() == 0:
        for item in data:
            user = IMS(
                id=item["id"],
                product_name=item["product_name"],
                quantity=item['quantity'],
                price=item['price']
            )
            db.session.add(user)    
        db.session.commit()


@app.route("/")
def home():
    data = IMS.query.all()
    return render_template("index.html", data=data)

@app.route("/price")
def price():
    return render_template("price.html")



if __name__ == "__main__":
    app.run(debug=True)