from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        try:
            meters = float(request.form.get("meters", 0))
            feet = meters * 3.28084
            result = f"{meters} meters = {feet} feet"
        except ValueError:
            result = "Invalid input"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)
