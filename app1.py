from flask import Flask, render_template, request, redirect
from flask_mysqldb import MySQL

app = Flask(__name__, template_folder="../templates")

app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "alan"
app.config["MYSQL_DB"] = "todo_db"

mysql = MySQL(app)

@app.route("/")
def home():
    cur = mysql.connection.cursor()
    cur.execute("SELECT id, text, priority, done FROM tasks ORDER BY id")
    rows = cur.fetchall()
    cur.close()

    tasks = [
        {
            "id": row[0],
            "text": row[1],
            "priority": row[2],
            "done": row[3]
        }
        for row in rows
    ]

    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    priority = request.form.get("priority")

    if task:
        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO tasks (text, priority, done) VALUES (%s, %s, %s)",
            (task, priority, False)
        )
        mysql.connection.commit()
        cur.close()

    return redirect("/")

@app.route("/delete/<int:id>")
def delete(id):
    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM tasks WHERE id = %s", (id,))
    mysql.connection.commit()
    cur.close()

    return redirect("/")

@app.route("/complete/<int:id>")
def complete(id):
    cur = mysql.connection.cursor()
    cur.execute("UPDATE tasks SET done = NOT done WHERE id = %s", (id,))
    mysql.connection.commit()
    cur.close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)