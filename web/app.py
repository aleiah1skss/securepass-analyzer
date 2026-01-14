from flask import Flask, render_template, request
import sys
import os

# Allow importing from src/
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(BASE_DIR)

from src.analyzer import analyze_password

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    report = None

    if request.method == "POST":
        password = request.form.get("password")

        if password:
            # Analyze password (in-memory only)
            report = analyze_password(password)

    return render_template("index.html", report=report)

if __name__ == "__main__":
    app.run(debug=True)
