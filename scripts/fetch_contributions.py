import json
from datetime import date
from pathlib import Path

import requests
from bs4 import BeautifulSoup


USERNAME = "Keerthi-Kireeti"
URL = f"https://github.com/users/{USERNAME}/contributions"
OUT = Path("data/contributions.json")


def main():
    response = requests.get(URL, timeout=30)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    days = []
    for day in soup.select("td[data-date][data-level], rect[data-date][data-level]"):
        day_date = day.get("data-date")
        level = int(day.get("data-level", 0))
        count = day.get("data-count")
        days.append({
            "date": day_date,
            "level": level,
            "count": int(count) if count and count.isdigit() else 0,
        })

    if not days:
        raise RuntimeError("No contribution days found in GitHub HTML")

    days.sort(key=lambda item: item["date"])
    counts = [item["count"] for item in days]
    current_streak = 0
    longest_streak = 0
    streak = 0
    for count in counts:
        if count > 0:
            streak += 1
            longest_streak = max(longest_streak, streak)
        else:
            streak = 0

    for item in reversed(days):
        if item["count"] > 0:
            current_streak += 1
        else:
            break

    monthly = {}
    for item in days:
        month = item["date"][:7]
        monthly[month] = monthly.get(month, 0) + item["count"]

    payload = {
        "username": USERNAME,
        "updated": date.today().isoformat(),
        "total": sum(counts),
        "current_streak": current_streak,
        "longest_streak": longest_streak,
        "best_day": max(counts, default=0),
        "monthly": monthly,
        "days": days,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
