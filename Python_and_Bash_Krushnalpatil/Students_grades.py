# 2. Student Grades
# Create a dictionary where the keys are student names and the values are their grades. Allow the user to:
# Add a new student and grade.
# Update an existing student's grade.
# Print all student grades.
# Use a dictionary and basic operations with if / else.


class_StudentGrades={
    "Alice": 85,
    "Bob": 92,
    "Charlie": 78
};

while True:
    scan = input("\n4Enter 1 to add a new student: \n"
                "Enter 2 to update an existing student's grade: \n"
                "Enter 3 to print all student grades: \n"
                "Enter 4 to exit: \n"
                )

    if scan == "1":
        name= input("Enter Student Name:")
        grade= int(input("Enter student grade:"))
        class_StudentGrades[name]= grade
        print(f"Added {name} whith grade {grade}")


    elif scan == "2":
        name = input("Enter Student Name to update:")
        if name in class_StudentGrades:
            grade = int(input("Enter Student grade:"))
            class_StudentGrades[name] = grade
            print(f"Updated {name} with grade {grade}")
        else:
            print(f"{name} not found in the records]")


    elif scan == "3":
        print("Student Grades:")
        for name in class_StudentGrades:
            print(f"{name}: {class_StudentGrades[name]}")         
    elif scan == "4":
        break

    else:
        print("Invalid option selected.")

    