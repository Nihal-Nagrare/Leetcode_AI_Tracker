import requests
import csv
import os
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()
def save_to_csv(solved):
    file_name = "database.csv"

    file_exists = os.path.exists(file_name)

    existing_ids = set()

    if file_exists:
        with open(file_name, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                existing_ids.add(row["Problem ID"])

    with open(file_name, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        if not file_exists:
            writer.writerow([
                "Date",
                "Problem ID",
                "Problem Name",
                "Difficulty",
                "Topic",
                "Status",
                "Time(min)",
                "Hint Used",
                "Notes"
            ])

        new_count = 0

        for p in solved:
            if str(p["id"]) not in existing_ids:
                writer.writerow([
                  datetime.now().strftime("%Y-%m-%d"),
                  p["id"],
                  p["title"],
                  p["difficulty"],
                  "",
                  "Solved",
                  "",
                  "",
                  ""
                ])
                new_count += 1

    print(f"\n✅ {new_count} new problem(s) added to database.csv")


url = "https://leetcode.com/api/problems/all/"

cookies = {
    "LEETCODE_SESSION": os.getenv("LEETCODE_SESSION")
}

response = requests.get(url, cookies=cookies)

print("Status Code:", response.status_code)

if response.status_code == 200:
    data = response.json()

    difficulty_map = {
        1: "Easy",
        2: "Medium",
        3: "Hard"
    }

    solved = []

    for problem in data["stat_status_pairs"]:
        if problem["status"] == "ac":
            solved.append({
                "id": problem["stat"]["frontend_question_id"],
                "title": problem["stat"]["question__title"],
                "slug": problem["stat"]["question__title_slug"],
                "difficulty": difficulty_map[problem["difficulty"]["level"]]
            })

    print(f"Total Solved: {len(solved)}")

    for p in solved:
        print(
            p["id"],
            "-",
            p["title"],
            "- Difficulty:",
            p["difficulty"]
        )
    save_to_csv(solved)
else:
    print("Error:", response.status_code)
    print(response.text)