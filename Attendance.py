
def calculate_attendance(classes_held, classes_attended):
    attendance_percentage = (classes_attended / classes_held) * 100

    print(f"Classes Held: {classes_held}")
    print(f"Classes Attended: {classes_attended}")
    print(f"Attendance: {attendance_percentage:.0f}%")

calculate_attendance(50, 40)
