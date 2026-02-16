from datetime import datetime

societies = [
    {"name": "ACM Chapter", "focus": "Programming", "fee": "500 PKR"},
    {"name": "IEEE Society", "focus": "Engineering", "fee": "400 PKR"},
    {"name": "Debating Society", "focus": "Public Speaking", "fee": "300 PKR"},
    {"name": "Social Welfare", "focus": "Community", "fee": "250 PKR"},
    {"name": "Media Club", "focus": "Design", "fee": "400 PKR"},
]

def generate_recommendation(goal, interests, time):
    results = []

    for s in societies:
        score = 50

        if goal.lower() in s["focus"].lower():
            score += 30

        for i in interests:
            if i.lower() in s["focus"].lower():
                score += 10

        if time == "high":
            score += 5

        results.append({
            "name": s["name"],
            "score": score,
            "reason": f"Based on your goal and interests in {s['focus']}"
        })

    results.sort(key=lambda x: x["score"], reverse=True)
    return results



def save_history(top_society, score):
    with open("data/history.txt", "a") as f:
        f.write(f"{datetime.now().date()},{top_society},{score}\n")


def get_history():
    history = []
    try:
        with open("data/history.txt", "r") as f:
            for line in f:
                date, society, score = line.strip().split(",")
                history.append({
                    "date": date,
                    "society": society,
                    "score": score
                })
    except:
        pass
    return history
