# Smart Attendance Tracker 📊

A Python-based desktop application designed to simplify student attendance management. The system allows teachers or class representatives to manage student records, mark daily attendance, view attendance reports, and generate analytical charts.

## 🎯 Project Overview

The Smart Attendance Tracker is developed using Python to make attendance recording and monitoring easier, more organized, and efficient.

It uses a graphical user interface (GUI) and CSV files to store student and attendance records.

## ✨ Features

- **Mark Attendance:** Record students as present or absent.
- **View Students:** Display registered student records.
- **Add New Students:** Register new students in the system.
- **View Reports:** Access attendance summaries.
- **Individual Attendance Report:** View attendance details for individual students.
- **Search Attendance:** Search attendance records using student details.
- **Generate Charts & Insights:** Create visual reports and attendance insights.
- **CSV Data Storage:** Store student and attendance records.
- **Exception Handling:** Handle invalid roll numbers using a custom exception.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Tkinter | Graphical user interface |
| Pandas | Data handling and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| CSV | Data storage |

## 📁 Project Structure

```text
Smart_Attendance_Tracker/
│
├── main.py
├── models.py
├── storage.py
├── analysis.py
├── generate_sample_data.py
├── test_student.py
│
├── data/
│   ├── students.csv
│   └── attendance.csv
│
├── reports/
│   ├── attendance_distribution.png
│   ├── attendance_insights.txt
│   ├── daily_attendance_trend.png
│   └── student_attendance.png
│
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/dishakh09/Smart-Attendance-Tracker.git
```

### 2. Navigate to the project folder

```bash
cd Smart-Attendance-Tracker
```

### 3. Install required libraries

```bash
pip install pandas numpy matplotlib
```

### 4. Run the application

```bash
python main.py
```

**Note:** Tkinter is included with many standard Python installations. If it is unavailable, install the appropriate Tk support for your operating system.

## 📈 Data Visualization

The project generates three analytical charts:

### Attendance Distribution
![Attendance Distribution](reports/attendance_distribution.png)

### Student-wise Attendance
![Student Attendance](reports/student_attendance.png)

### Daily Attendance Trend
![Daily Attendance Trend](reports/daily_attendance_trend.png)

## 👩‍💻 Project Team

Developed as a first-semester Python capstone project.

| Disha Khandelwal | 2601010124 |

**University:** K.R. Mangalam University  
**Programme:** B.Tech Computer Science and Engineering  
**Semester:** 1st Semester  
**Section:** CSE-B  
**Subject:** Programming for Problem Solving Using Python  
**Faculty Mentor:** Jyoti Yadav

## 🚀 Future Improvements

- Database integration for improved data management.
- Export attendance reports to
