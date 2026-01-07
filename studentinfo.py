def calculate_grade(marks):
    avg = sum(marks) / len(marks)
    if avg >= 90:
        return 'S'
    elif avg >= 80:
        return 'A'
    elif avg >= 65:
        return 'B'
    elif avg >= 50:
        return 'C'
    elif avg >= 40:
        return 'D'
    else:
        return 'F'

def get_student_details():
    name = input("Enter student name: ")
    department = input("Enter department: ")
    semester = input("Enter semester: ")
    marks = []
    for i in range(3):
        while True:
            try:
                mark = float(input(f"Enter marks for subject {i+1}: "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                else:
                    print("Invalid marks. Please enter between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")
    grade = calculate_grade(marks)
    return {
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "grade": grade
    }

def main():
    student = get_student_details()
    print("\nStudent Details:")
    print(f"Name: {student['name']}")
    print(f"Department: {student['department']}")
    print(f"Semester: {student['semester']}")
    print(f"Marks: {student['marks']}")
    print(f"Grade: {student['grade']}")

if __name__ == "__main__":
    main()