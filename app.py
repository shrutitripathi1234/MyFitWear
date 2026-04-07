from flask import session

from flask import Flask, render_template, request, redirect, session
import sqlite3


app = Flask(__name__)
app.secret_key = "mysecretkey"
# DB create
def init_db():
    conn = sqlite3.connect("users.db")
    conn.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT UNIQUE,
        password TEXT
    )''')
    conn.close()

init_db()

# Home
@app.route("/")
def home():
    if 'user' in session:
        return render_template("index.html")
    else:
        return redirect("/login")

# Men
@app.route("/men")
def men():
    return render_template("men.html")

# Women
@app.route("/women")
def women():
    return render_template("women.html")

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password))
        user = cursor.fetchone()

        if user:
            session['user'] = email
            return redirect("/dashboard")
        else:
            return render_template("login.html", message="Invalid Email or Password ❌")

    return render_template("login.html")

# Register (ADD THIS ALSO)
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        try:
            cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                           (name, email, password))
            conn.commit()
            return render_template("register.html", message="Registered Successfully ✅")
        except:
            return render_template("register.html", message="Email already exists ❌")

    return render_template("register.html")
@app.route("/dashboard")
def dashboard():
    if 'user' in session:
        return render_template("dashboard.html", user=session['user'])
    else:
        return redirect("/login")
@app.route("/logout")
def logout():
    session.pop('user', None)
    return redirect("/login")
# ALWAYS LAST
if __name__ == "__main__":
    app.run(debug=True)