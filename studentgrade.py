from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/result", methods=["POST"])
def result():

    name = request.form["name"]

    m1 = int(request.form["maths"])
    m2 = int(request.form["science"])
    m3 = int(request.form["english"])

    total = m1 + m2 + m3
    percentage = total / 3


    if percentage >= 90:
        grade = "A+"
        message = "Excellent Performance!"
    elif percentage >= 75:
        grade = "A"
        message = "Very Good!"
    elif percentage >= 60:
        grade = "B"
        message = "Good Work!"
    elif percentage >= 40:
        grade = "C"
        message = "Keep Practising!"
    else:
        grade = "F"
        message = "Needs Improvement!"

        return render_template(
            "result.html",
            name=name,
            total=total,
            percentage=round(percentage, 2),
            grade=grade,
            message=message
        )


if __name__ == "__main__":
    app.run(debug=True)