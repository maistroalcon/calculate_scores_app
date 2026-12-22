from flask import Flask, render_template, request
from calculator import calculate_scores_mean

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    assessment_name = ""
    if request.method == "POST":
        assessment_name = request.form.get("assessment_name", "").strip()
        subjects = request.form.getlist("subject")
        earned_list = request.form.getlist("earned")
        total_list = request.form.getlist("total")
        entries = []
        try:
            for sub, earn, tot in zip(subjects, earned_list, total_list):
                if sub.strip() == "" and earn.strip() == "" and tot.strip() == "":
                    continue

                entries.append({
                    "subject": sub,
                    "earned": earn,
                    "total": tot,
                })

            result = calculate_scores_mean(entries)
            if result is None:
                error = "please enter a subject score"
        except (ValueError, KeyError) as exc:
            error = str(exc) or "marks must be greater than 0"

    return render_template(
        "index.html",
        result=result,
        error=error,
        assessment_name=assessment_name,
    )


if __name__ == "__main__":
    app.run(debug=True)