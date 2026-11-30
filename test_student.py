
from storage import load_students, save_attendance
from models import Attendance

# Load all students
students = load_students()

# Create attendance object
attendance = Attendance()

# Mark attendance manually
attendance.mark_all_students(students)

attendance.display_attendance()

# Show attendance summary
attendance.attendance_summary()

# Save attendance
save_attendance(attendance.records)