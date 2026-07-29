from flask import Flask, render_template, request
app = Flask(__name__)
@app.route("/")
def index():
    return render_template("style.css")

if __name__ == "__main_-":
 app.run(debug=True)
    