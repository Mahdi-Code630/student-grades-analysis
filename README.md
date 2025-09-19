# Student Grades Analysis

This Python project analyzes student grades stored in a CSV file (`grade.csv`).  
The CSV file should follow this structure:

name,grade1,grade2,grade3,...
mandana,5,7,3,15
hamid,3,9,4,20,9,1,8,16,0,5,2,4,7,2,1
sina,19,10,19,6,8,14,3
...


---

## Functions

### 1. `student_grades()`
Calculates and prints the average grade for each student.

**Example Output:**
The average of mandana is 7.50
The average of hamid is 6.13
...

---

### 2. `ascending_order()`
Prints students in **ascending order** based on their average grades.

**Example Output:**
hamid the ascending order is 6.13
mandana the ascending order is 7.50
...

---

### 3. `Top_three_averages()`
Displays the **top three students** with the highest average grades.

**Example Output:**
sarvin,11.38
sina,11.29
sara,9.75

---

### 4. `Three_low_grades()`
Displays the **three students with the lowest average grades**.

**Example Output:**
6.13
7.50
8.33

---

### 5. `Average_grades()`
Calculates and prints the **overall average** across all students and grades.

**Example Output:**
8.40

---

## How to Run

Simply run the Python script:

```bash
python your_script_name.py
All functions will execute sequentially, and the output will be printed to the console.

Notes:

The CSV file should be in the same directory as the script.

The first column must be the student’s name, followed by their grades.

All averages are displayed with two decimal points.

Suggestions for Improvement:

Save outputs to a new CSV file.

Allow the script to accept a CSV file path from the user.

Visualize averages using charts (e.g., matplotlib).