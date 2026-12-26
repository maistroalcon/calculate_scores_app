from datetime import datetime
import json
import os
from flask import Flask, redirect, render_template, request, url_for
from calculator import calculate_scores_mean

app = Flask(__name__)

histouryfile = os.path.join(os.path.dirname(__file__), "history.json")


def load_histoury():
    if not os.path.exists(histouryfile):
        return []
    try:
        with open(histouryfile, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        return []



def save_to_histoury(assessment_name, result):
    records = load_histoury()
    records.insert(0, {
        "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
        "assessment_name": assessment_name or "Untitled Assessment",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "count": result["count"],
        "mean_ratio": result["mean_ratio"],
        "mean_percent": result["mean_percent"],
        "rows": result["rows"],
    })

    with open(histouryfile, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None
    assessment_name = ""
    entries = []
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
            else:
                save_to_histoury(assessment_name, result)
        except (ValueError, KeyError) as exc:
            error = str(exc) or "marks must be greater than 0"

    return render_template(
        "index.html",
        result=result,
        error=error,
        assessment_name=assessment_name,
    )


@app.route("/history")
def history():
    return render_template("history.html", records=load_histoury())


@app.route("/history/clear", methods=["POST"])
def clear_history():
    if os.path.exists(histouryfile):
        os.remove(histouryfile)
    return redirect(url_for("history"))


if __name__ == "__main__":
    app.run(debug=True)