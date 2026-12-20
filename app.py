from flask import Flask, render_template, request
from calculator import calculate_scores_mean

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method =="POST":
        subjects = request.form.getlist("subject")
        earned_list = request.form.getlist("earned")

    entries = []
    try:
        for sub, earn, tot in zip(subject, earned_list, total_list):
            if strip() == "" and earn.strip() =="" and tot.strip() =="":
                continue

                entries.append({
                    "subject" :sub,
                    "earned" :earn,
                    "total" : tot,
                })

            result = calculate_scores_mean(entries)
            if result is None:
                error = "please enter a subject score"
    except (ValueError, KeyError) as exc:
        error = str(exc) or "marks must be greater than 0"

    return render_template("index.html", result = result, error=error)

if __name__ == "__main__":
    app.run(debug=True)