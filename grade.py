def get_grade_and_comment(mark):
    if mark >= 90:
        return 'A', 'Excellent work! Keep it up.'
    elif mark >= 80:
        return 'B', 'Good job! Room for minor improvements.'
    elif mark >= 70:
        return 'C', 'Satisfactory. Focus on key areas.'
    elif mark >= 60:
        return 'D', 'Needs improvement. Seek help if needed.'
    else:
        return 'F', 'Failed. Retake and study harder.'

results = []

while True:
    name = input("Enter student name: ")
    try:
        mark = float(input("Enter marks (0-100): "))
        if not (0 <= mark <= 100):
            print("Invalid marks. Please enter a value between 0 and 100.")
            continue
        grade, comment = get_grade_and_comment(mark)
        result = {'name': name, 'mark': mark, 'grade': grade, 'comment': comment}
        results.append(result)
        print(f"Grade: {grade} - {comment}")
    except ValueError:
        print("Invalid input. Please enter a numeric value for marks.")
    
    cont = input("Add another student? (y/n): ").lower()
    if cont != 'y':
        break

print("\nAll Results:")
for res in results:
    print(f"Name: {res['name']}, Mark: {res['mark']}, Grade: {res['grade']}, Comment: {res['comment']}")
