def calculate_scores_mean(entries):
    """
    entries :list of dictionaries, e.g:[{"subject":"Math", "earned": 2, "total" : 7}]
    Returns a dictionary with formatted subject rows and overall mean values or None if empty
    """
    if not entries:
        return None
    rows = []
    ratios = []

    for item in entries :
        subject = str(item.get("subject", "untitled")).strip() or "untitled"
        earned = float(item["earned"])
        total = float(item["total"])

        if total <= 0:
            raise ValueError(f"total marks must be greater than 0 for {subject}")

        ratio = earned/total
        percent = ratio*100
        ratios.append(ratio)
        rows.append({
            "subject" : subject,
            "earned" : earned,
            "total" : total,
            "ratio" : ratio,
            "percent" : percent,
        })

    mean_ratio = sum(ratios) / len(ratios)
    mean_percent = mean_ratio * 100

    return {
        "rows" : rows,
        "count" : len(rows),
        "mean_ratio" : mean_ratio,
        "mean_percent" : mean_percent,
    }

if __name__ == "__main__":
    sample = [
        {"subject": "Math", "earned": 2, "total": 7},
        {"subject": "Physics", "earned": 3, "total": 44},
    ]
    result = calculate_scores_mean(sample)
    print(result)