from flask import Flask, render_template
from profiles import team_members
import os

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chi-siamo")
def chi_siamo():
    return render_template("about.html", members=team_members)

@app.route("/servizi")
def servizi():
    return render_template("services.html")

@app.route("/contatti")
def contatti():
    return render_template("contact.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
