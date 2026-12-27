import math
from flask import Flask, request, render_template
from wine import train

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8192
names, model, x, _, metrics = train()
bounds = dict(zip(names, zip(x.min(axis=0), x.max(axis=0))))
sample = dict(zip(names, x[0]))


@app.get("/health")
def health():
    return {"status": "ok"}


@app.route("/", methods=["GET", "POST"])
def index():
    values = request.form if request.method == "POST" else sample
    score = error = None
    if request.method == "POST":
        try:
            if set(values) != set(names):
                raise ValueError
            row = []
            for key, (low, high) in bounds.items():
                value = float(values[key])
                if len(values.getlist(key)) != 1 or not math.isfinite(value) or not low <= value <= high:
                    raise ValueError
                row.append(value)
            score = round(float(model.predict([row])[0].clip(0, 10)), 2)
        except ValueError:
            error = "Enter one number within the displayed range for each measurement."
    return render_template("index.html", bounds=bounds, values=values, score=score,
                           error=error, metrics=metrics), 400 if error else 200


if __name__ == "__main__":
    app.run(port=8080)
