import csv
import subprocess

CSV_FILE = "database.csv"

print("========== Leetcode AI Tracker ==========")
print("1. Add New Problem")
print("2. View All Problems")
print("3. Search Problem")
print("4. Delete Problem")
print("5. Edit Problem")
print("6. Statistics")
print("7. Assistance")
print("8. Search by Difficulty")
print("9. Search by Topic")
print("10. Sort Problems")
print("11. Dashboard")
print("12. Sort by Difficulty")
print("13. Sync with Leetcode")

choice = input("\nEnter your choice: ")

# ---------------- ADD PROBLEM ---------------- #

if choice == "1":

    date = input("Date (YYYY-MM-DD): ")
    problem_id = input("Problem ID: ")
    problem_name = input("Problem Name: ")
    difficulty = input("Difficulty (Easy/Medium/Hard): ")
    topic = input("Topic: ")
    status = input("Status (Solved/Unsolved): ")
    time_taken = input("Time (minutes): ")
    hint = input("Hint Used (Yes/No): ")
    notes = input("Notes: ")

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow([
            date,
            problem_id,
            problem_name,
            difficulty,
            topic,
            status,
            time_taken,
            hint,
            notes
        ])

    print("\n✅ Problem added successfully!")

# ---------------- VIEW ALL ---------------- #

elif choice == "2":

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)

        header = next(reader)

        print("\n================ ALL PROBLEMS ================\n")

        print(
            f"{'Date':<12}"
            f"{'ID':<8}"
            f"{'Problem':<30}"
            f"{'Difficulty':<12}"
            f"{'Topic':<18}"
            f"{'Status'}"
        )

        print("-" * 95)

        for row in reader:

            print(
                f"{row[0]:<12}"
                f"{row[1]:<8}"
                f"{row[2]:<30}"
                f"{row[3]:<12}"
                f"{row[4]:<18}"
                f"{row[5]}"
            )

# ---------------- SEARCH ---------------- #

elif choice == "3":

    search = input("Enter problem name: ").strip().lower()

    found = False

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            if search in row[2].strip().lower():

                found = True

                print("\n========== PROBLEM FOUND ==========\n")

                print(f"Date        : {row[0]}")
                print(f"Problem ID  : {row[1]}")
                print(f"Problem     : {row[2]}")
                print(f"Difficulty  : {row[3]}")
                print(f"Topic       : {row[4]}")
                print(f"Status      : {row[5]}")
                print(f"Time Taken  : {row[6]} minutes")
                print(f"Hint Used   : {row[7]}")
                print(f"Notes       : {row[8]}")

                break

    if not found:
        print("\n❌ Problem not found.")

# ---------------- DELETE ---------------- #

elif choice == "4":

    delete_name = input("Enter problem name to delete: ").strip().lower()

    rows = []

    deleted = False

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)

        header = next(reader)

        rows.append(header)

        for row in reader:

            if row[2].strip().lower() == delete_name:

                deleted = True
                continue

            rows.append(row)

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerows(rows)

    if deleted:
        print("\n✅ Problem deleted successfully!")

    else:
        print("\n❌ Problem not found.")

# ---------- Continue with Part 2 below ----------
# ---------------- EDIT PROBLEM ---------------- #

elif choice == "5":

    problem_to_edit = input("Enter problem name to edit: ").strip().lower()

    rows = []
    edited = False

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)

        header = next(reader)
        rows.append(header)

        for row in reader:

            if row[2].strip().lower() == problem_to_edit:

                edited = True

                print("\nLeave blank to keep old value.\n")

                date = input(f"Date [{row[0]}]: ") or row[0]
                problem_id = input(f"Problem ID [{row[1]}]: ") or row[1]
                problem_name = input(f"Problem Name [{row[2]}]: ") or row[2]
                difficulty = input(f"Difficulty [{row[3]}]: ") or row[3]
                topic = input(f"Topic [{row[4]}]: ") or row[4]
                status = input(f"Status [{row[5]}]: ") or row[5]
                time_taken = input(f"Time [{row[6]}]: ") or row[6]
                hint = input(f"Hint Used [{row[7]}]: ") or row[7]
                notes = input(f"Notes [{row[8]}]: ") or row[8]

                rows.append([
                    date,
                    problem_id,
                    problem_name,
                    difficulty,
                    topic,
                    status,
                    time_taken,
                    hint,
                    notes
                ])

            else:
                rows.append(row)

    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)
        writer.writerows(rows)

    if edited:
        print("\n✅ Problem updated successfully!")

    else:
        print("\n❌ Problem not found.")

# ---------------- STATISTICS ---------------- #

elif choice == "6":

    total = easy = medium = hard = 0

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)
        next(reader)

        for row in reader:

            total += 1

            difficulty = row[3].strip().lower()

            if difficulty == "easy":
                easy += 1

            elif difficulty == "medium":
                medium += 1

            elif difficulty == "hard":
                hard += 1

    print("\n========== STATISTICS ==========\n")
    print(f"Total Problems : {total}")
    print(f"Easy           : {easy}")
    print(f"Medium         : {medium}")
    print(f"Hard           : {hard}")

# ---------------- AI ASSISTANCE ---------------- #

elif choice == "7":

    total = easy = medium = hard = 0

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)
        next(reader)

        for row in reader:

            total += 1

            diff = row[3].strip().lower()

            if diff == "easy":
                easy += 1

            elif diff == "medium":
                medium += 1

            elif diff == "hard":
                hard += 1

    print("\n========== AI ASSISTANCE ==========\n")

    if total == 0:

        print("No data found.")

    else:

        print(f"Easy   : {easy}")
        print(f"Medium : {medium}")
        print(f"Hard   : {hard}")

        if easy > medium and easy > hard:

            print("\nRecommendation:")
            print("Start solving more Medium problems.")

        elif medium > hard:

            print("\nRecommendation:")
            print("You are progressing well. Begin Hard problems.")

        else:

            print("\nRecommendation:")
            print("Excellent balance. Keep practicing.")

# ---------------- SEARCH BY DIFFICULTY ---------------- #

elif choice == "8":

    difficulty = input("Enter difficulty (Easy/Medium/Hard): ").strip().lower()

    found = False

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)
        next(reader)

        for row in reader:

            if row[3].strip().lower() == difficulty:

                found = True

                print(f"{row[2]} ({row[3]})")

    if not found:

        print("No problems found.")

# ---------------- SEARCH BY TOPIC ---------------- #

elif choice == "9":

    topic = input("Enter topic: ").strip().lower()

    found = False

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)
        next(reader)

        for row in reader:

            if topic in row[4].strip().lower():

                found = True

                print("\n------------------------")

                print(f"Problem : {row[2]}")
                print(f"Difficulty : {row[3]}")
                print(f"Status : {row[5]}")

    if not found:

        print("No problems found.")
# ---------------- SORT PROBLEMS ---------------- #

elif choice == "10":

    print("\nSort by:")
    print("1. Date")
    print("2. Problem Name")
    print("3. Difficulty")

    sort_choice = input("Enter choice: ")

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:

        reader = csv.reader(file)

        header = next(reader)
        rows = list(reader)

    if sort_choice == "1":

        rows.sort(key=lambda x: x[0])

    elif sort_choice == "2":

        rows.sort(key=lambda x: x[2].lower())

    elif sort_choice == "3":

        order = {
            "easy":1,
            "medium":2,
            "hard":3
        }

        rows.sort(
            key=lambda x: order.get(
                x[3].lower(),99
            )
            )
    else:

        print("Invalid choice.")
        exit()

    print("\n========== SORTED ==========\n")

    print(f"{'Date':<12}{'ID':<8}{'Problem':<30}{'Difficulty':<12}{'Status'}")

    print("-"*75)

    for row in rows:

        print(
            f"{row[0]:<12}"
            f"{row[1]:<8}"
            f"{row[2]:<30}"
            f"{row[3]:<12}"
            f"{row[5]}"
        )

# ---------------- DASHBOARD ---------------- #

elif choice == "11":

    total = solved = unsolved = 0
    easy = medium = hard = 0
    total_time = 0

    with open(CSV_FILE,"r",newline="",encoding="utf-8") as file:

        reader = csv.reader(file)

        next(reader)

        for row in reader:

            total += 1

            difficulty = row[3].lower()

            if difficulty == "easy":
                easy += 1
            elif difficulty == "medium":
                medium += 1
            elif difficulty == "hard":
                hard += 1

            status = row[5].lower()

            if status == "solved":
                solved += 1
            else:
                unsolved += 1

            try:
                total_time += int(row[6])
            except:
                pass

    avg = total_time/total if total else 0

    print("\n========== DASHBOARD ==========\n")

    print(f"Total Problems : {total}")
    print(f"Solved         : {solved}")
    print(f"Unsolved       : {unsolved}")

    print()

    print(f"Easy           : {easy}")
    print(f"Medium         : {medium}")
    print(f"Hard           : {hard}")

    print()

    print(f"Average Time   : {avg:.2f} minutes")

    if total:

        print(f"Solve Rate     : {(solved/total)*100:.2f}%")

# ---------------- SORT BY DIFFICULTY ---------------- #

elif choice == "12":

    with open(CSV_FILE,"r",newline="",encoding="utf-8") as file:

        reader = csv.reader(file)

        header = next(reader)

        rows = list(reader)

    difficulty_order = {
        "easy":1,
        "medium":2,
        "hard":3
    }

    rows.sort(
        key=lambda x:
        difficulty_order.get(
            x[3].lower(),
            99
        )
    )

    print("\n====== SORTED BY DIFFICULTY ======\n")

    print(f"{'Date':<12}{'Problem':<30}{'Difficulty':<12}")

    print("-"*60)

    for row in rows:

        print(
            f"{row[0]:<12}"
            f"{row[2]:<30}"
            f"{row[3]}"
        )

# ---------------- LEETCODE SYNC ---------------- #

elif choice == "13":

    print("\nSyncing with LeetCode...\n")

    subprocess.run(
        ["python","leetcode_fetch.py"]
    )

else:

    print("Invalid choice!")