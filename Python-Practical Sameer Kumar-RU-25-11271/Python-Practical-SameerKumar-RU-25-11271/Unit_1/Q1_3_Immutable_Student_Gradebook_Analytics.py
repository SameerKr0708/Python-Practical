# Name        : Sameer Kumar
# Roll Number : RU-25-11271
# Unit        : 1 - Python Fundamentals, Strings & Tuples
# Question    : 1.3 - Immutable Student Gradebook Analytics

PASS_MARK = 40  # minimum marks per subject (out of 100)


def letter_grade(pct):
    if pct >= 90:
        return "A"
    if pct >= 75:
        return "B"
    if pct >= 60:
        return "C"
    if pct >= 40:
        return "D"
    return "F"


def read_marks(prompt):
    while True:
        try:
            m = float(input(prompt))
            if 0 <= m <= 100:
                return m
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Please enter a valid number.")


def main():
    while True:
        try:
            n = int(input("Number of students: "))
            if n > 0:
                break
            print("  Enter a positive number.")
        except ValueError:
            print("  Please enter a valid integer.")

    students = []
    for i in range(1, n + 1):
        print(f"\n--- Student {i} ---")
        roll_no = input("Roll no : ")
        name = input("Name    : ")
        marks = tuple(read_marks(f"Marks in subject {j} (out of 100): ") for j in range(1, 5))
        students.append((roll_no, name, marks))
    students = tuple(students)  # nested tuple: (roll_no, name, (m1, m2, m3, m4))

    results = []
    for roll_no, name, (m1, m2, m3, m4) in students:  # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 4
        passed_all = all(m >= PASS_MARK for m in (m1, m2, m3, m4))
        results.append((roll_no, name, total, pct, letter_grade(pct), passed_all))
    results = tuple(results)

    print("\n" + "=" * 70)
    print(f"{'Roll':<8}{'Name':<18}{'Total':>8}{'Percent':>10}{'Grade':>7}{'All Pass':>10}")
    print("-" * 70)
    for roll_no, name, total, pct, grade, ok in results:
        print(f"{roll_no:<8}{name:<18}{total:>8.1f}{pct:>9.2f}%{grade:>7}{'Yes' if ok else 'No':>10}")
    print("=" * 70)

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"Class topper   : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer  : {lowest[1]} ({lowest[3]:.2f}%)")

    subject_marks = tuple(zip(*(s[2] for s in students)))  # column-wise via unpacking
    print("Subject-wise averages:")
    for idx, col in enumerate(subject_marks, start=1):
        print(f"  Subject {idx}: {sum(col) / len(col):.2f}")

    print(f"Students passing all subjects: {sum(1 for r in results if r[5])} of {n}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("\nRanked list (by percentage):")
    for rank, nm in enumerate(ranked, start=1):
        pct = next(r[3] for r in results if r[1] == nm)
        print(f"  {rank}. {nm:<18}{pct:>6.2f}%")
    print("Ranked tuple:", ranked)


if __name__ == "__main__":
    main()
