from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add")
def add():
    return render_template("add_edit.html")

@app.route("/edit/<int:item_id>")
def edit(item_id):
    return render_template("add_edit.html", item_id=item_id)

@app.route("/tips")
def tips():
    return render_template("tips.html")

if __name__ == "__main__":
    app.run(debug=True)
