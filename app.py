from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

def db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="NewPassword123!",
        database="school_db"
    )

@app.route("/")
def home():
    return redirect(url_for("list_student"))

@app.route("/add")
def add_student():
    return render_template("addStudent.html")

@app.route("/save", methods=["POST"])
def save_student():
    conn = db()
    cursor = conn.cursor()

    photo_data = request.form["photo_data"]  # full data URI

    sql = """
        INSERT INTO students (idno, lastname, firstname, course, level, photo)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (
        request.form["idno"],
        request.form["lastname"],
        request.form["firstname"],
        request.form["course"],
        request.form["level"],
        photo_data
    ))

    conn.commit()
    return redirect(url_for("list_student"))

@app.route("/list")
@app.route("/list/<int:selected_id>")
def list_student(selected_id=None):
    conn = db()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students ORDER BY id DESC")
    students = cursor.fetchall()

    selected_student = None
    if selected_id:
        cursor.execute("SELECT * FROM students WHERE id = %s", (selected_id,))
        selected_student = cursor.fetchone()

    return render_template("index.html",
                           students=students,
                           selected_student=selected_student)

@app.route("/delete/<int:id>")
def delete_student(id):
    conn = db()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    conn.commit()
    return redirect(url_for("list_student"))

if __name__ == "__main__":
    app.run(debug=True)
