from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def about():
    return render_template("about.html")

@app.route("/triathlon/")
def triathlon():
    return render_template("triathlon.html")

@app.route("/projects/")
def projects():
    return render_template("projects.html")

@app.route("/cv/")
def cv():
    return render_template("cv.html")