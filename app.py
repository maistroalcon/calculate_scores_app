print("welcome to the app that calculates mean (average) of your scores so u dont have to!")
print("we will first ask you to input the score you got and then the subject for it")

scores = []
entries = []

while True:
    add_subjects = input("\n do you want to add a new subject? > (YES/NO)").strip().upper()

    if add_subjects == "YES":
        subject = input("input the subject name > ").strip()

        try:
            earned = float(input("input the score (plain numbers (decimals included > ))"))
            total = float(input("input how many marks the test was for (plain number) > "))
        except ValueError:
            print("invalid number. subject was not added")
            continue

        if total <= 0:
            print("total marks must be greater than 0")
            continue

        ratio = earned / total
        scores.append(ratio)
        entries.append((subject, earned, total))
        print(f"added {subject}: {earned} / {total} ({ratio * 100:.2f}%)")

    elif add_subjects == "NO":
        break

    else:
        print("type YES or NO")

print("\n ---summary---")
if len(scores) == 0:
    print("no subjects entered")
else:
    for subjects, earned, total in entries:
        print(f"{subjects}: {earned}/{total} ({(earned / total) * 100:.2f}%)")

    mean_ratio = sum(scores) / len(scores)
    print(f"\n mean score: {mean_ratio:.4f} ({mean_ratio * 100:.2f}%)")