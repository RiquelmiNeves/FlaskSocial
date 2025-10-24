from flask import Flask, render_template, request , jsonify
import json , os

app_rick = Flask(__name__, template_folder='templates')

@app_rick.route("/")
def inicial():
    return render_template("index.html")

@app_rick.route("/login")
def login():
    return render_template("login.html")

@app_rick.route("/cadastro")
def cadastro():
    return render_template("cadastro.html")


if __name__ == "__main__":
    app_rick.run(port=8032, debug=True)