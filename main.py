working_days = int(input("Enter total number of working days: "))
absent_days = int(input("Enter total number of days absent: "))

attended_days = working_days - absent_days
attendance_percentage = (attended_days / working_days) * 100

print("Attendance Percentage:", attendance_percentage)

if attendance_percentage < 75:
    print("Student is NOT eligible to sit for the exam.")
else:
    print("Student is eligible to sit for the exam.")
