from flask import Flask, render_template, request

app = Flask(__name__)

# Home Page
@app.route("/")
def register():
    return render_template("register.html")


# Handle Form Submission
@app.route("/submit", methods=["POST"])
def submit():

    name = request.form["name"]
    email = request.form["email"]
    password = request.form["password"]

    return render_template(
        "success.html",
        name=name,
        email=email,
        password=password
    )


if __name__ == "__main__":
    app.run(debug=True)