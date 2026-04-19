from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/grade", methods=["GET", "POST"])
def grade():
    if request.method == "POST":
        score = int(request.form["score"])

        if score >= 90:
            msg = "A baho"
        elif score >= 70:
            msg = "B baho"
        elif score >= 50:
            msg = "C baho"
        else:
            msg = "Yiqildingiz"

        return render_template("result20.html", msg=msg)

    return render_template("index20.html")

if __name__ == "__main__":
    app.run(debug=True)
