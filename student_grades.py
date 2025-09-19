import csv
from statistics import mean
def student_grades():
    with open("grade.csv") as f :
        reader = csv.reader(f)
        for line in reader:
            name = line[0]
            grade = []
            for lines in line[1:] :
                grade.append(int(lines))
            print ("the avarage %s is %3.2f" % (name ,mean(grade)))
    
def ascending_order():
    s = dict()

    with open("grade.csv") as g:
        reader = csv.reader(g)
        for row in reader:
            name = row[0]
            gr = mean(list(map(int, row[1:])))
            s[name] = gr
    #print(s)
    sort = sorted(s.items(), key=lambda x:x[1])
    for name , gra in sort:
        print(f"{name} the ascending order is {gra:.2f}")


def Top_three_averages():
    grades = {}
    with open("grade.csv") as a:
        reader = csv.reader(a)
        for line in reader:
            name = line[0]
            grade = []
            for t  in line[1:]:
                grade.append(int(t))
                grades[name] = mean(grade)
    sort = sorted(grades.items(),key=lambda x:x[1],reverse=True)
    for name , grade in sort[:3]:
        print(f"{name},{grade:.2f}")


def Three_low_grades():
    grades = {}
    with open("grade.csv") as a:
        reader = csv.reader(a)
        for line in reader:
            name = line[0]
            grade = []
            for t  in line[1:]:
                grade.append(int(t))
                grades[name] = mean(grade)
    sort = sorted(grades.items(),key=lambda x:x[1])
    for name , grade in sort[:3]:
        print(f"{grade:.2f}")


def Average_grades():
    AllGrade = []
    with open("grade.csv") as a:
        reader = csv.reader(a)
        for line in reader:
            for t  in line[1:]:
                AllGrade.append(float(t))
            
    print(f"{mean(AllGrade):.2f}")


if __name__ == "__main__":
    student_grades()
    print("\n")
    ascending_order()
    print("\n")
    Top_three_averages()
    print("\n")
    Three_low_grades()
    print("\n")
    Average_grades()
    print("\n")