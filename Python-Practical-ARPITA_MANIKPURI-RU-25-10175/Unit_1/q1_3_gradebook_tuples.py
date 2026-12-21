# Name: ARPITA MANIKPURI | ERP/Roll No: RU-25-10175 | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics (tuples only)

SUBJECTS = ("Maths", "Physics", "Chemistry", "English")
PASS_MARK = 40

def read_marks():
    marks = []
    for subject in SUBJECTS:
        while True:
            try:
                m = int(input(f"    {subject} marks (0-100): "))
                if 0 <= m <= 100:
                    marks.append(m)
                    break
                print("    Marks must be between 0 and 100.")
            except ValueError:
                print("    Enter a whole number.")
    return tuple(marks)

def read_students():
    n = int(input("Number of students: "))
    students = []
    for _ in range(n):
        roll = input("Roll no: ")
        name = input("Name: ")
        print(f"  Enter marks for {name}:")
        students.append((roll, name, read_marks()))
    return tuple(students)

def grade(pct):
    if pct >= 90: return "A"
    if pct >= 75: return "B"
    if pct >= 60: return "C"
    if pct >= 40: return "D"
    return "F"

def analyse(students):
    # Unpack each student tuple into named parts and build immutable results
    results = []
    for roll, name, (m1, m2, m3, m4) in students:
        total = m1 + m2 + m3 + m4
        pct = total / 4
        results.append((roll, name, total, round(pct, 2), grade(pct)))
    return tuple(results)

def main():
    students = read_students()
    if not students:
        print("No students entered.")
        return
    results = analyse(students)
    n = len(students)

    print("\n{:<8}{:<15}{:>8}{:>10}{:>6}".format("Roll", "Name", "Total", "Pct", "Grade"))
    for roll, name, total, pct, g in results:
        print("{:<8}{:<15}{:>8}{:>10.2f}{:>6}".format(roll, name, total, pct, g))

    topper = max(results, key=lambda r: r[2])
    lowest = min(results, key=lambda r: r[2])
    print(f"\nClass topper : {topper[1]} ({topper[2]})")
    print(f"Lowest scorer: {lowest[1]} ({lowest[2]})")

    print("\nSubject-wise averages:")
    for i, subject in enumerate(SUBJECTS):
        avg = sum(s[2][i] for s in students) / n
        print(f"  {subject:<10}: {avg:.2f}")

    passed_all = sum(1 for s in students if all(m >= PASS_MARK for m in s[2]))
    print(f"\nStudents passing all subjects: {passed_all}")

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("Ranked by percentage:", ranked)

if __name__ == "__main__":
    main()
