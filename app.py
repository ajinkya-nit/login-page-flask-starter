from flask import Flask, request, redirect, url_for, session, Response, render_template

app = Flask(__name__)
app.secret_key = "supersecret"  # Move this line after app initialization

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session["user"] = username
            return redirect(url_for("welcome"))
        else:  # Missing colon after else
            return Response("Invalid credentials", mimetype="text/plain")
    
    return render_template("login.html")

@app.route("/welcome")
def welcome():
    if "user" in session:
        return render_template("welcome.html", user=session["user"])
    return redirect(url_for("login"))

@app.route("/logout")

def logout():
    session.pop("user",None)
    return redirect(url_for("login"))