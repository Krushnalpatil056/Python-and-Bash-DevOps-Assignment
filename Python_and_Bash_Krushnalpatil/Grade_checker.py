# 1. Grade Checker
# Take a score as input and print the grade based on the following:
# 90+ : “A”
# 80–89 : “B”
# 70–79 : “C”
# 60–69 : “D”
# Below 60 : “F”
# Use a basic if / else statement to determine the grade.

Scan_score = int(input("Enter The Score: "))
if Scan_score >= 0 and Scan_score <= 100:
    
    if Scan_score >=90:
        print("A")
    elif Scan_score >=80 and Scan_score <=89:
        print("B")
    elif Scan_score >=70 and Scan_score <=79:
        print("C")
    elif Scan_score >=60 and Scan_score <=69:
        print("D")
    else:
        print("F")

else:
    print("Invalid Score Entered")