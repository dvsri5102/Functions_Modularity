def process_scores(students):
    averages = {}
    for std,marks in students.items():
        total = 0
        for mark in marks:
            total += mark
        average = round(total/len(marks),2)
        averages[std] = average
    return averages
    
    
def classify_grades(students):
    Grades = {}
    average = process_scores(students)
    for std,averages in average.items():
        if averages >= 90:
            Grade = "A"
        elif averages < 90 and averages >= 75:
            Grade = "B"
        elif averages < 75 and averages >= 60:
            Grade = "C"
        elif averages < 60:
            Grade = "F"
        Grades[std] = (averages,Grade)
    return Grades
    
def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")
    passed = 0
    failed = 0
    Total_students = len(classified)
    report1 = {}
    report = classify_grades(classified)
    for std,(avg,grade) in report.items():
        if avg >= passing_avg:
            status = "PASS"
        else:
            status = "FAIL"
        
        report1[std] = (avg,grade,status)  
        
    for std,(avg,grade,status) in report1.items():
        print(f"{std}    | Avg: {avg}  | Grade: {grade} | Status: {status}")
        
        if status == "PASS":
            passed += 1
        else:
            failed += 1
            
    return Total_students,passed,failed
    
    
students = {
    "Alice" : [85,99,76,54,90],
    "Bob" : [65,23,45,90,78],
    "Clara" : [34,78,48,92,100]
}

Total_students,passed,failed = generate_report(students)
print("================================")
print(f"Total Students : {Total_students}\nPassed         : {passed}\nFailed         : {failed}")