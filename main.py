import tkinter as tk
from gpa_calculator import (
    Subject,
    FrenchSubject,
    GPAApp,
    load_subjects_from_file,
    load_french_subjects_from_file,
    save_subjects_to_file,
    final_score_computer,
    compute_gpa,
    average_quiz,
    grade_to_gpa,
    grade_computer,
)


def american_menu():
    print("You have chosen the american system.")
    print("Press 1 if you want to enter grades")
    print("Press 2 if you want to compute your gpa from grade.txt")
    print("Press 3 if you want to compute your average gpa in 1 subject")
    return int(input("Enter your choice: "))


def enter_grades_manually():
    choice = input("Do you want to enter the default subjects? (y/n)(freshman II): ").strip().lower()
    if choice == "y":
        try:
            subjects = load_subjects_from_file("gradeDefault.txt")
        except FileNotFoundError:
            print("gradeDefault.txt not found.")
            return
        print("Default subjects loaded.")
        for s in subjects:
            quiz_grades = []
            num_quizzes = int(input(f"Enter the number of quizzes for {s.name}: "))
            for j in range(num_quizzes):
                grade = float(input(f"Enter quiz grade {j + 1}: "))
                quiz_grades.append(grade)
            s.average_quiz = average_quiz(quiz_grades)

            s.midterm = float(input(f"Enter your midterm grade in {s.name}: "))
            s.final_exam = float(input(f"Enter your final exam grade in {s.name}: "))
            lab_choice = input("Do you want the default lab and attendance grades? (y/n): ").strip().lower()
            if lab_choice == "y":
                s.attendance_lab = 100
                print("Default lab and attendance grades will be used.")
            else:
                s.attendance_lab = float(input("Enter your lab and attendance grade combined: "))

            final_grade = final_score_computer(s)
            final_pct = grade_computer(final_grade, 100)
            gpa = grade_to_gpa(final_pct)
            print(f"Final grade for {s.name}: {final_pct:.2f}")
            print(f"GPA for {s.name}: {gpa:.2f}")

    elif choice == "n":
        num_subjects = int(input("How many subjects do you want to enter? "))
        subjects = []
        for i in range(num_subjects):
            s = Subject()
            s.name = input(f"Enter the name of subject {i + 1}: ")
            num_quizzes = int(input(f"How many quizzes do you have in {s.name}? "))
            quiz_grades = []
            for _ in range(num_quizzes):
                grade = float(input("Enter quiz grade: "))
                quiz_grades.append(grade)
            s.average_quiz = average_quiz(quiz_grades)
            s.quiz_percentage = float(input(f"Enter the percentage of quizzes in {s.name}: "))
            s.midterm = float(input(f"Enter your midterm grade in {s.name}: "))
            s.midterm_percentage = float(input(f"Enter the percentage of midterm in {s.name}: "))
            s.final_exam = float(input(f"Enter your final exam grade in {s.name}: "))
            s.final_percentage = float(input(f"Enter the percentage of final exam in {s.name}: "))
            subjects.append(s)
        save_subjects_to_file("grade.txt", subjects)
        print("Subjects saved to grade.txt")


def compute_gpa_from_file():
    import os
    if not os.path.exists("grade.txt"):
        print("Error: grade.txt does not exist yet.")
        return
    subjects = load_subjects_from_file("grade.txt")
    choice = input("Do you want to know your grade in each subject (y/n)? ").strip().lower()
    if choice == "y":
        for s in subjects:
            print(f"Grade for {s.name}: {final_score_computer(s):.2f}")
    if subjects:
        print(f"Your gpa is {compute_gpa(subjects):.2f}")
    else:
        print("No grade found in grade.txt")


def launch_gui():
    root = tk.Tk()
    app = GPAApp(root)
    root.mainloop()


def main():
    print("\t Welcome to the GPA calculator")
    print("\t This program will help you calculate your GPA based on your grades")
    print()
    print("How would you like to use the calculator?")
    print("Press 1 for Command Line Interface (CLI)")
    print("Press 2 for Graphical Interface (GUI)")
    mode = int(input("Enter your choice: "))

    if mode == 2:
        launch_gui()
        return

    print("\t You can either enter your grades manually or load them from a file")
    print("\t If you want to compute your grades from a file, modify the grade.txt file and put your grades in it")
    input("Press enter to continue...")

    system_choice = int(input("Are you in the american system or the french system? (1 for american, 2 for french): "))

    if system_choice == 2:
        print("You have chosen the french system.")
        print("Press 1 if you want to enter grades")
        print("Press 2 if you want to compute your gpa from french_grade.txt")
        french_choice = int(input("Enter your choice: "))
        if french_choice == 2:
            import os
            if not os.path.exists("french_grade.txt"):
                print("Error: french_grade.txt does not exist yet.")
                return
            french_subjects = load_french_subjects_from_file("french_grade.txt")
            if french_subjects:
                total = 0
                total_coef = 0
                for s in french_subjects:
                    print(f"{s.name}: average quiz={s.average_quiz}, midterm={s.midterm}, final={s.final_exam}")
                    avg = (s.average_quiz + s.midterm + s.final_exam) / 3 * s.coefficient
                    total += avg
                    total_coef += s.coefficient
                overall = total / total_coef if total_coef > 0 else 0
                print(f"Overall average: {overall:.2f}")
            else:
                print("No grades found.")
        else:
            # manual entry for french system
            num = int(input("How many subjects? "))
            french_subjects = []
            for i in range(num):
                fs = FrenchSubject()
                fs.name = input(f"Subject {i+1} name: ")
                fs.average_quiz = float(input("Average quiz grade: "))
                fs.midterm = float(input("Midterm grade: "))
                fs.final_exam = float(input("Final exam grade: "))
                fs.coefficient = int(input("Coefficient: "))
                french_subjects.append(fs)
            with open("french_grade.txt", "w") as f:
                for fs in french_subjects:
                    f.write(f"{fs.name},{fs.average_quiz},{fs.midterm},{fs.final_exam},{fs.coefficient}\n")
            print("Data saved to french_grade.txt")
    else:
        choice = american_menu()
        if choice == 1:
            enter_grades_manually()
        elif choice == 2:
            compute_gpa_from_file()
        elif choice == 3:
            print("Feature: average gpa in 1 subject")
            num_quizzes = int(input("How many quizzes? "))
            quiz_grades = [float(input(f"Quiz {i+1}: ")) for i in range(num_quizzes)]
            avg_quiz = average_quiz(quiz_grades)
            midterm = float(input("Midterm grade: "))
            final_exam = float(input("Final exam grade: "))
            lab = float(input("Lab/attendance grade: "))
            quiz_pct = float(input("Quiz percentage: "))
            mid_pct = float(input("Midterm percentage: "))
            final_pct = float(input("Final percentage: "))
            lab_pct = float(input("Lab/attendance percentage: "))
            subj = Subject(
                average_quiz=avg_quiz,
                midterm=midterm,
                final_exam=final_exam,
                attendance_lab=lab,
                quiz_percentage=quiz_pct,
                midterm_percentage=mid_pct,
                final_percentage=final_pct,
                attendance_lab_percentage=lab_pct,
            )
            final_grade = final_score_computer(subj)
            final_pct = grade_computer(final_grade, 100)
            gpa = grade_to_gpa(final_pct)
            print(f"Final grade: {final_pct:.2f}")
            print(f"GPA: {gpa:.2f}")


if __name__ == "__main__":
    main()
