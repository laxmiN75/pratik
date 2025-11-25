from flask import flask, request

app=flask(_name_)

@app.route("/")
def index():
    name= request.args.get("name", "")
    return f"<h1>Welcome, {name}</h1>"
