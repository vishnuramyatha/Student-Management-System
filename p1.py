students={}
def calculate_grade(avg):
    if avg>=90:
        return "a+"
    elif avg>=80:
        return "a"
    elif avg>=70:
        return "b"
    elif avg>=60:
        return "c"
    elif avg>50:
        return "d"
    else:
        return "f"
def add_students():
    roll=input("enter roll number")
    if roll in students:
        print("students already exists")
        return
    name=input("enter students name:")
    marks=[]
    for i in range(3):
        mark=float(input(f"enter marks of subject{i+1}:"))
        marks.append(mark)
    total=sum(marks)
    average=total/len(marks)
    grade=calculate_grade(average)
    students[roll]={
        "Name":name,
        "marks":marks,
        "total":total,
        "average":average,
        "grade":grade
        }
    print("student record added successfully")
def search_student():
    roll=input("enter roll no.")
    if roll in students:
       s=students[roll]
       print("\n student details")
       print("-------------------")
       print("roll no:",roll)
       print("name:",s["Name"])
       print("total:",s["total"])
       print("avserage:",round(s["average"],2))
       print("grade:",s[grade])
    else:
        print("student not found")
def display_students():
    if not students:
        print("no student records found")
        return
    print("\n all student records")
    print("-"*60)
    for roll,s in students,items():
         print("roll number:",roll)
         print("roll no:",roll)
         print("name:",s["Name"])
         print("total:",s["total"])
         print("avserage:",round(s["average"],2))
         print("grade:",s[grade])
         print("-"*60)
while True:
    print("\n ======STUDENT RECORD MANAGEMENT SYSTEM=====")
    print("1.Add student Record")
    print("2.Search student details")
    print("3.Display records")
    print("4.exit")
    choice=input("enter your choice:")
    if choice=="1":
        add_students()
    elif choice=="2":
        search_student()
    elif choice=="3":
        display_students()
    elif choice=="4":
        print("Thank you")
        break
    else:
        print("invalid choice!please try again")
              
