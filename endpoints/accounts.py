from main import app
from flask import Flask, render_template, json, jsonify



# -------------- Frontend -------------- #

@app.route("/")
def login_page():
    return render_template("login.html")