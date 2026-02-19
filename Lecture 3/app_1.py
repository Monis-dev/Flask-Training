from flask import Flask, render_template

app = Flask(__name__)

@app.route("/show/<int:age>")
def show(age):
    return render_template("index.html", age=age)

if __name__ == "__main__":
    app.run(debug=True)