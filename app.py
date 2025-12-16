from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# In-memory storage
timesheets = []

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = request.form["username"]
        role = request.form["role"]

        if role == "employee":
            return redirect(f"/employee/{user}")
        else:
            return redirect("/manager")

    return render_template("login.html")

@app.route("/employee/<name>", methods=["GET", "POST"])
def employee(name):
    if request.method == "POST":
        data = {
            "name": name,
            "date": request.form["date"],
            "hours": request.form["hours"],
            "work": request.form["work"],
            "status": "Pending"
        }
        timesheets.append(data)

    return render_template("employee.html", name=name, sheets=timesheets)

@app.route("/manager")
def manager():
    return render_template("manager.html", sheets=timesheets)

@app.route("/update/<int:index>/<status>")
def update(index, status):
    timesheets[index]["status"] = status
    return redirect("/manager")

app.run(debug=True)
