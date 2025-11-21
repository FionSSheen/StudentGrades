# Student Grade Calculator (Python)

A simple and beginner-friendly Python project that calculates a student’s **total marks, percentage, and grade** based on the marks entered for each subject.

This project includes:
- Input validation  
- Percentage calculation  
- Grade assignment  
- Clean, formatted output  
- Python best practices  
- Virtual environment setup instructions  

Features

 Takes student name and marks for multiple subjects  
 Validates marks (0–100 only)  
 Calculates:
- Total marks  
- Percentage  
- Grade (A+, A, B, C, D, F)

 Presents results in a clean tabular format  
 Beginner-friendly and easy to understand  
 Great for portfolio or academic showcase  

Requirements

- Python 3.x  
- VS Code (optional but recommended)


Project Structure

StudentGrades/
│── student_grades.py
│── .gitignore
│── README.md
└── .venv/ # Not uploaded to GitHub

How to Run This Project

Create a Virtual Environment
python -m venv .venv

2. Activate the Environment
PowerShell (Windows):
.\.venv\Scripts\Activate.ps1

CMD (Windows):
.\.venv\Scripts\activate

macOS/Linux:
source .venv/bin/activate


3️. Install Dependencies (if any in future)
pip install -r requirements.txt


4️. Run the Program
python student_grades.py


Sample Output
Name        : Christy
Math        : 80
Physics     : 60
Chemistry   : 75
English     : 90
Computer    : 95

Total       : 400 / 500
Percentage  : 80.00%
Grade       : A


Future Enhancements (Optional Ideas)

Save results to CSV
Add pass/fail for each subject
Add GUI using Tkinter
Create login system
Build a Flask web version
Support multiple students

License
This project is open-source and available under the MIT License.

Author
Fion S. Sheen
Beginner Python learner | B.Tech IT Student | Exploring AI & Programming 

