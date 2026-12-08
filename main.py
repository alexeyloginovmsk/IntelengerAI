import config
from datetime import timedelta
from flask import Flask, render_template, json, jsonify

app = Flask(__name__)
app.config.update(SECRET_KEY=config.SECRET_KEY)
app.permanent_session_lifetime = timedelta(days=365)





from endpoints.accounts import *
from endpoints.ai_client import ask_ai




if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=3000)