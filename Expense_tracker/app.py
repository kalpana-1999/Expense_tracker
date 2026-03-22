from flask import Flask, render_template, request, redirect, url_for
from db_config import get_connection
from datetime import date
import requests
from dotenv import load_dotenv
import os
load_dotenv()

app = Flask(__name__)

@app.route("/")
def index():
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    expenses = cursor.fetchall()
    cursor.execute("SELECT category, SUM(amount) FROM expenses GROUP BY category")
    summary = cursor.fetchall()
    conn.close()

    # Aaj ki date
    today = date.today().strftime("%d %B %Y")

    # Weather API
    city    = "Patna"
    api_key = os.getenv("Weather_API_key")
    url     = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data     = response.json()
        weather  = {
            "city"        : city,
            "temp"        : data["main"]["temp"],
            "description" : data["weather"][0]["description"],
            "humidity"    : data["main"]["humidity"]
        }
    except:
        weather = None

    return render_template("index.html",
        expenses=expenses,
        summary=summary,
        weather=weather,
        today=today
    )

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title    = request.form["title"]
        amount   = request.form["amount"]
        category = request.form["category"]
        conn     = get_connection()
        cursor   = conn.cursor()
        cursor.execute(
            "INSERT INTO expenses (title, amount, category, date) VALUES (%s,%s,%s,%s)",
            (title, amount, category, date.today())
        )
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    return render_template("add.html")

@app.route("/delete/<int:id>")
def delete(id):
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=%s", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    conn   = get_connection()
    cursor = conn.cursor()
    if request.method == "POST":
        new_amount = request.form["amount"]
        cursor.execute(
            "UPDATE expenses SET amount=%s WHERE id=%s",
            (new_amount, id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    cursor.execute("SELECT * FROM expenses WHERE id=%s", (id,))
    expense = cursor.fetchone()
    conn.close()
    return render_template("update.html", expense=expense)

@app.route("/details")
def details():
    conn   = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM expenses
        ORDER BY date DESC
    """)
    expenses = cursor.fetchall()
    conn.close()
    return render_template("details.html", expenses=expenses)

if __name__ == "__main__":
    app.run(debug=True)