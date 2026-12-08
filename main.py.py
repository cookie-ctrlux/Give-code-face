#AS GRADE CHECKER

print("WELCOME STUDENT, TO THE GRADE CHECKER")

while True:
    student_name = input("Please enter your full name: ")
    
    if student_name == "" or student_name == " " or student_name == "." or student_name == "," or student_name == "none" or student_name == "None":
        print("Invalid name, please enter a valid name.")
    else:
        break
# I realized while testing i could just enter a space or dot to be accepted as a valid name so I added conditions to check for that. Using a loop, it forces the user to enter a valid name before they can move on so I applied that to my other instances as well.

while True:
    year = input("What year are you in? (e.g. 1,2,3,4): ")
    
    if year not in ["1", "2", "3", "4"]:
        print("Invalid year, please enter a valid year (1,2,3,4).")
    else:
        break

#--------------LISTS-----------------
course_names = []
course_grades = []
letters = []
#------------------------------------

#NOTE: The lists above are used to store the course names, grades, and letter grade equivalents for each course so that the total score, average and final print have all the relevant data stored from the student's entry.

#-----------------variables-----------------
n = 3
total_score = 0 
#---------------------------------------------

# In the beginning, I was going to have the user input the course names all at once before they inputted their scores but that proved to be quite tricky. After some research i found that a loop could be used to do this.
for i in range(1, 4):
    # i in the line above is used to keep track of the number of courses the student has entered and displays which number they are on currently. The range being set from 1 to 4 caps the number of courses at 3 as 4 is not included in this range.
    print("Course", i)
    while True:
        course_name = input("Please enter your course name: ")
        
        if course_name == "" or course_name == " " or course_name == "." or course_name == "," or course_name == "none" or course_name == "None":
            print("Invalid course name, please enter a valid course name.")   
        else:
            break
    course_names.append(course_name)

    while True:
            try:
                course_grade = float (input("Please enter your course score (0-100): "))
                
            except ValueError:
                print("Invalid input. Please enter a valid number.")
                continue
# (A.I. assisted) I added the try and except to ensure that if the user entered anything that was not a valid score, the program would not crash and instead mimic the loop for entering the course name and have the user enter a valid score.
            if course_grade < 0 or course_grade > 100:
                print("Invalid score. Please enter a score between 0 and 100.")
            else:
                break
    course_grades.append(course_grade)
#NOTE: The code for the loops above were found on the Geeks for Geeks website.
#NOTE: The code above was supposedly supposed to take in the course name and score for 3 courses, but with each time the loop runs, it overwrites the previous course name and score so I learned i need to use a list to amend this issue.
    #-------------------------------
    if 80 <= course_grade <= 100:
        letter = "A"
    elif 70 <= course_grade < 80:
        letter = "B"
    elif 60 <= course_grade < 70:
        letter = "C"
    elif 50 <= course_grade < 60:
        letter = "D"
    elif 40 <= course_grade < 50:
        letter = "E"
    else:
        letter = "F"

    letters.append(letter)
    #-------------------------------

#-----------GRADE CALCULATIONS----------------

total_score = sum(course_grades)

average_score = total_score / n     

if average_score >= 65:
    overall_verdict = "PASS"
else:
    overall_verdict = "FAIL"
    
#-----------------------------------------------    

    
print("STUDENT GRADE REPORT")
print("--------Student Details--------")
print("Student Name: ", student_name)
print("Year: ", year)

print("--------Grades--------")
print("Total Score: ", total_score)
print("Average Score: ", average_score)
print("Overall Verdict: ", overall_verdict)

print("--------Course Breakdown--------")
#NOTE: Honestly, I had to copy and paste the code below from the loop because I was having issues with the app not printing the course names, grades and letter grades
for i in range(1, 4):
    print("Course", i,":", course_names[i-1], "Score:", course_grades[i-1], "Letter Grade:", letters[i-1])
    
print("Thank you for using the Grade Checker.")
#NOTE: (A.I. assisted) here, I used i-1 to access the right course name, score, and letter that had been stored in the lists. As Python starts the index from 0, 1 needs to be subtracted from i to access the right information in the list despite the display showing that its course 1,2,3,.