from flask import Flask, render_template, request, redirect,session
import mysql.connector

app = Flask(__name__)
app.secret_key = "mysecretkey"

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="studentdb"
    )



@app.route("/")
def login_page():
    return render_template("login.html")
@app.route("/students")
def students():

    if "user" not in session:
        return redirect("/")

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template("index.html",students=students)


@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username=%s AND password=%s",
        (username, password)
    )

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:
        session["user"] = username
        return redirect("/students")

    return render_template(
        "login.html",
        error="Invalid Username or Password"
    )


@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    email = request.form["email"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students(name,email) VALUES(%s,%s)",
        (name, email)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/students")


@app.route("/delete/<int:id>")
def delete(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/students")


@app.route("/edit/<int:id>")
def edit(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id=%s",
        (id,)
    )

    student = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template("edit.html", student=student)


@app.route("/update/<int:id>", methods=["POST"])
def update(id):

    name = request.form["name"]
    email = request.form["email"]

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE students
        SET name=%s,
            email=%s
        WHERE id=%s
        """,
        (name, email, id)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect("/students")

@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)