'''

                                                NOTE       
                                        Name : Anuraj Vishwakarma
                                        Enrollment : 0176CS231036  
                                        Year : 3RD  Section : A
                                        BATCH - 6 (MTF) - 12:10 PM
                                        COLLEGE :  LNCTE 

'''
import random

students = []
scores = []
current_student = None
is_logged_in = False
is_admin = False

def register():
    print("\n--- Student Registration ---")
    username = input("Enter Username: ")
    for student in students:
        if student['username'] == username:
            print("Username already exists!")
            return
    password = input("Enter Password: ")
    name = input("Enter Full Name: ")
    roll_no = input("Enter Roll No: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")
    address = input("Enter Address: ")
    dob = input("Enter DOB (DD-MM-YYYY): ")
    gender = input("Enter Gender (M/F): ")
    department = input("Enter Department: ")
    year = input("Enter Year: ")
    student = {
        "username": username,
        "password": password,
        "name": name,
        "roll_no": roll_no,
        "email": email,
        "phone": phone,
        "address": address,
        "dob": dob,
        "gender": gender,
        "department": department,
        "year": year
    }
    students.append(student)
    print("Registration successful!")

def login():
    global current_student, is_logged_in, is_admin
    print("\n--- Login ---")
    username = input("Enter Username: ")
    password = input("Enter Password: ")
    if username == "admin" and password == "admin123":
        is_logged_in = True
        is_admin = True
        print("Admin login successful!")
        return
    for student in students:
        if student['username'] == username and student['password'] == password:
            current_student = student
            is_logged_in = True
            is_admin = False
            print(f"Welcome {current_student['name']}! Login successful!")
            return
    print("Invalid credentials!")

def logout():
    global current_student, is_logged_in, is_admin
    if is_logged_in:
        print("Logged out successfully.")
        current_student = None
        is_logged_in = False
        is_admin = False
    else:
        print("No one is logged in.")

def show_profile():
    if not is_logged_in or is_admin:
        print("Login as a student to view profile.")
        return
    print("\n--- Student Profile ---")
    for key, value in current_student.items():
        print(f"{key.capitalize()}: {value}")

def update_profile():
    if not is_logged_in or is_admin:
        print("Login as a student to update profile.")
        return
    print("\n--- Update Profile ---")
    fields = ['name', 'email', 'phone', 'department', 'year', 'address']
    for key in fields:
        new_val = input(f"Update {key} (current: {current_student[key]}): ")
        if new_val.strip():
            current_student[key] = new_val
    print("Profile updated successfully!")

questions = {
    "DSA": [
        ("What will be the output of reversing the list [10, 20, 30, 40] using slicing?",
         ["[10, 20, 30, 40]", "[40, 30, 20, 10]", "[30, 40, 10, 20]", "Error"],
         "[40, 30, 20, 10]"),
        ("What is the output of: stack = [1,2,3]; stack.pop(); print(stack)?",
         ["[1, 2]", "[1, 2, 3]", "[3]", "Error"],
         "[1, 2]"),
        ("If arr = [5,2,9,1], what will be the output of arr.sort(); print(arr)?",
         ["[5,2,9,1]", "[1,2,5,9]", "[9,5,2,1]", "Error"],
         "[1,2,5,9]"),
        ("For a queue implemented using list q=[1,2,3]; what happens after q.pop(0)?",
         ["Removes last element", "Removes first element", "Removes middle element", "Error"],
         "Removes first element"),
        ("What will print(sum([1,2,3,4])) return?",
         ["10", "9", "Error", "None"],
         "10")
    ],
    "DBMS": [
        ("What will the query SELECT COUNT(*) FROM Students; return?",
         ["Number of columns", "Number of rows", "All data", "Sum of numeric fields"],
         "Number of rows"),
        ("What does the WHERE clause do in SQL?",
         ["Sorts results", "Filters rows based on condition", "Deletes data", "Joins tables"],
         "Filters rows based on condition"),
        ("Which SQL statement will change a student's name?",
         ["UPDATE Students SET name='John' WHERE id=1;",
          "SELECT name='John' FROM Students;",
          "INSERT name='John' INTO Students;",
          "ALTER Students name='John';"],
         "UPDATE Students SET name='John' WHERE id=1;"),
        ("What is the result of SELECT * FROM Students WHERE marks > 90;",
         ["Shows students with marks greater than 90",
          "Deletes all marks below 90",
          "Updates marks to 90",
          "Creates new table"],
         "Shows students with marks greater than 90"),
        ("Which command removes a table permanently?",
         ["DELETE", "DROP", "TRUNCATE", "REMOVE"],
         "DROP")
    ],
    "PYTHON": [
        ("What will be printed by print('Hello' * 3)?",
         ["Hello", "HelloHelloHello", "Error", "3Hello"],
         "HelloHelloHello"),
        ("What will print(len(['a','b',['c','d']])) output?",
         ["2", "3", "4", "Error"],
         "3"),
        ("What will be the output of: x = [1,2,3]; print(x[1])?",
         ["1", "2", "3", "Error"],
         "2"),
        ("What is the output of: for i in range(2): print(i, end=' ')?",
         ["1 2", "0 1", "2 3", "Error"],
         "0 1"),
        ("What is the output of: print('A' in 'Apple')?",
         ["True", "False", "Error", "None"],
         "True")
    ]
}

def attempt_quiz():
    if not is_logged_in or is_admin:
        print("Only students can attempt quiz.")
        return
    print("\nAvailable Categories: DSA, DBMS, PYTHON")
    category = input("Choose category: ").upper()
    if category not in questions:
        print("Invalid category.")
        return
    quiz_qs = questions[category][:]
    random.shuffle(quiz_qs)
    score = 0
    total = len(quiz_qs)
    attempted = False
    i = 0
    while i < total:
        q = quiz_qs[i][0]
        opts = quiz_qs[i][1]
        ans = quiz_qs[i][2]
        print(f"\nQ{i+1}. {q}")
        j = 0
        while j < len(opts):
            print(f"  {j+1}. {opts[j]}")
            j += 1
        try:
            choice = int(input("Your answer (1-4): "))
            if choice >= 1 and choice <= 4:
                attempted = True
                if opts[choice - 1] == ans:
                    score += 1
        except:
            print("Invalid input, skipping question.")
        i += 1
    if attempted:
        print(f"\nYour Score: {score}/{total}")
        scores.append({
            "roll_no": current_student['roll_no'],
            "category": category,
            "marks": f"{score}/{total}"
        })
        print("Your score has been recorded!")
    else:
        print("Quiz not attempted. No score recorded.")

def view_all_scores():
    if not scores:
        print("No score records found.")
        return
    print("\n--- All Quiz Records ---")
    k = 0
    while k < len(scores):
        s = scores[k]
        print(f"{s['roll_no']} | {s['category']} | {s['marks']}")
        k += 1

def main():
    while True:
        print("\n===== QUIZ SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        ch = input("Enter your choice: ")
        if ch == '1':
            register()
        elif ch == '2':
            login()
            if is_logged_in:
                if is_admin:
                    while True:
                        print("\n--- Admin Panel ---")
                        print("1. View All Scores\n2. Logout")
                        a = input("Enter choice: ")
                        if a == '1':
                            view_all_scores()
                        elif a == '2':
                            logout()
                            break
                        else:
                            print("Invalid choice.")
                else:
                    while is_logged_in:
                        print("\n--- Student Menu ---")
                        print("1. Attempt Quiz\n2. View Profile\n3. Update Profile\n4. Logout")
                        s = input("Enter choice: ")
                        if s == '1':
                            attempt_quiz()
                        elif s == '2':
                            show_profile()
                        elif s == '3':
                            update_profile()
                        elif s == '4':
                            logout()
                        else:
                            print("Invalid choice.")
        elif ch == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid input.")

if __name__ == "__main__":
    main()
