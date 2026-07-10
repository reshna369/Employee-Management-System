dctStudents = {
    "5001" :{
        "strName" : "Rahul",
        "intAge" : 21,
        "strGender" : "Male",
        "strCourse" : "Python",
        "strCity" : "Kochi",
        "fltMarks" : 87.0,
    },
    "5002" :{
        "strName" : "Reena",
        "intAge" : 31,
        "strGender" : "Female",
        "strCourse" : "PHP",
        "strCity" : "Kannur",
        "fltMarks" : 90.0,
    },
    "5003" :{
        "strName" : "John",
        "intAge" : 24,
        "strGender" : "Male",
        "strCourse" : "Java",
        "strCity" : "Calicut",
        "fltMarks" : 75.0,
    },
    "5004" :{
        "strName" : "Jay",
        "intAge" : 27,
        "strGender" : "Male",
        "strCourse" : "Python",
        "strCity" : "Palakkad",
        "fltMarks" : 65.0,
    },
    "5005" :{
        "strName" : "Sherlin",
        "intAge" : 22,
        "strGender" : "Female",
        "strCourse" : "Python",
        "strCity" : "Kochi",
        "fltMarks" : 95.0,
    }
}

# To display all students details
def fn_display_all_students():
    print("\n********************* All Students *********************")
    for studentID, student in dctStudents.items():
        print(f"\n{studentID}")
        print(f"Name : {student["strName"]}")
        print(f"Age : {student["intAge"]}")
        print(f"Gender : {student["strGender"]}")
        print(f"Course : {student["strCourse"]}")
        print(f"City : {student["strCity"]}")
        print(f"Marks : {student["fltMarks"]}")

# To get the student details with the student ID
def fn_search_student(strStudentId:str):
    student = dctStudents.get(strStudentId)
    if student:
        print( f"Name : {student["strName"]}")
        print(f"Course : {student["strCourse"]}")
        print(f"Marks : {student["fltMarks"]}")
    else:
        print("Student Not found!!")

# To update the city based on student id
def fn_update_city(strStudentId:str, strNewCity:str):
    student = dctStudents.get(strStudentId)
    if student:
        student["strCity"] = strNewCity
        print(f"Name : {student["strName"]}")
        print(f"Course : {student["strCourse"]}")
        print(f"City : {student["strCity"]}")
        print("City has been updated successfully!")
    else:
        print("Student Not found!!")

# To update the marks of the student
def fn_update_marks(strStudentId:str, fltNewMarks:float):
    student = dctStudents.get(strStudentId)
    if student:
        student["fltMarks"] = fltNewMarks
        print(f"Name : {student["strName"]}")
        print(f"Course : {student["strCourse"]}")
        print(f"Marks : {student["fltMarks"]}")
    else:
        print("Student Not found!!")

def fn_delete_student(strStudentId:str):
    student = dctStudents.get(strStudentId)
    if student:
        dctDeletedStudent = dctStudents.pop(strStudentId)
        print(f"The following student has been deleted successfully!\n{dctDeletedStudent}")
    else:
        print("Student Not found!!")

def fn_count_students():
    intTotalCount = len(dctStudents)
    print(f"\n***************************************************\nTotal Students: {intTotalCount}")

def fn_find_top_scorer():
    fltTopScore = 0.0
    topScorerId = 0
    for key in dctStudents:
        if dctStudents[key]["fltMarks"] > fltTopScore:
            fltTopScore = float(dctStudents[key]["fltMarks"])
            topScorerId = key
    if len(dctStudents) > 0:
        print(f"\n***************************************************\nTop Scorer\n{dctStudents[topScorerId]["strName"]}\n{dctStudents[topScorerId]["fltMarks"]}")
    else:
        print(f"There are no students in the List!")

fn_display_all_students()

# # To search Student Details
strStudentID = input(f"\nTo Display the Student Details, Enter Student ID: \n")
blnFoundStudent = fn_search_student(strStudentId=strStudentID)

# To Update City
strStudentID = input(f"\nTo Update the city, Enter Student ID: \n")
strNewCity = input("Enter New city to be updated:\n")
fn_update_city(strStudentId=strStudentID, strNewCity=strNewCity)

# # To Update Marks
strStudentID = input(f"\nTo Update the Marks, Enter Student ID: \n")
fltNewMarks = float(input("Enter New Marks to be updated:\n"))
fn_update_marks(strStudentId=strStudentID, fltNewMarks=fltNewMarks)

# # To Delete Student
strStudentID = input(f"\nTo Delete the Student, Enter Student ID: \n")
fn_delete_student(strStudentId=strStudentID)

fn_display_all_students()

# # To show Total count of students
fn_count_students()

# # To show Top Scorer
fn_find_top_scorer()