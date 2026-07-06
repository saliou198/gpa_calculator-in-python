from dataclasses import dataclass, field
from typing import List


@dataclass
class Subject:
    name: str = ""
    average_quiz: float = 0.0
    midterm: float = 0.0
    final_exam: float = 0.0
    quiz_percentage: float = 0.0
    midterm_percentage: float = 0.0
    final_percentage: float = 0.0
    attendance_lab: float = 0.0
    attendance_lab_percentage: float = 0.0
    coefficient: int = 1


@dataclass
class FrenchSubject:
    name: str = ""
    average_quiz: float = 0.0
    midterm: float = 0.0
    final_exam: float = 0.0
    coefficient: int = 1


def grade_to_gpa(grade: float) -> float:
    if grade >= 97:
        return 4.0
    elif grade >= 93:
        return 4.0
    elif grade >= 90:
        return 3.7
    elif grade >= 87:
        return 3.3
    elif grade >= 83:
        return 3.0
    elif grade >= 80:
        return 2.7
    elif grade >= 77:
        return 2.3
    elif grade >= 74:
        return 2.0
    elif grade >= 70:
        return 1.7
    elif grade >= 67:
        return 1.3
    elif grade >= 65:
        return 1.0
    else:
        return 0.0


def grade_computer(final_grade: float, score_percentage: int) -> float:
    return (final_grade * score_percentage) / 100.0


def final_score_computer(subject: Subject) -> float:
    total = (
        subject.average_quiz * (subject.quiz_percentage / 100)
        + subject.midterm * (subject.midterm_percentage / 100)
        + subject.final_exam * (subject.final_percentage / 100)
        + subject.attendance_lab * (subject.attendance_lab_percentage / 100)
    )
    return total


def compute_gpa(subjects: List[Subject]) -> float:
    total_gpa = 0.0
    total_coefficient = 0

    for subject in subjects:
        final_grade = final_score_computer(subject)
        final_grade_pct = grade_computer(final_grade, 100)
        gpa = grade_to_gpa(final_grade_pct)
        total_gpa += gpa * subject.coefficient
        total_coefficient += subject.coefficient

    return total_gpa / total_coefficient if total_coefficient > 0 else 0.0


def average_quiz(grades: List[float]) -> float:
    return sum(grades) / len(grades) if grades else 0.0


def load_subjects_from_file(filename: str) -> List[Subject]:
    subjects = []
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) < 6:
                continue
            name = parts[0]
            avg_quiz, quiz_pct = _parse_pct(parts[1])
            midterm, mid_pct = _parse_pct(parts[2])
            final_exam, final_pct = _parse_pct(parts[3])
            attendance, attendance_pct = _parse_pct(parts[4])
            coef = int(parts[5])
            subjects.append(
                Subject(
                    name=name,
                    average_quiz=avg_quiz,
                    midterm=midterm,
                    final_exam=final_exam,
                    quiz_percentage=quiz_pct,
                    midterm_percentage=mid_pct,
                    final_percentage=final_pct,
                    attendance_lab=attendance,
                    attendance_lab_percentage=attendance_pct,
                    coefficient=coef,
                )
            )
    return subjects


def load_french_subjects_from_file(filename: str) -> List[FrenchSubject]:
    subjects = []
    with open(filename, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(",")
            if len(parts) < 4:
                continue
            name = parts[0]
            avg_quiz = float(parts[1])
            midterm = float(parts[2])
            final_exam = float(parts[3])
            coef = int(parts[4]) if len(parts) > 4 else 1
            subjects.append(
                FrenchSubject(
                    name=name,
                    average_quiz=avg_quiz,
                    midterm=midterm,
                    final_exam=final_exam,
                    coefficient=coef,
                )
            )
    return subjects


def save_subjects_to_file(filename: str, subjects: List[Subject]) -> None:
    with open(filename, "w") as f:
        for s in subjects:
            f.write(
                f"{s.name},{s.average_quiz}({s.quiz_percentage}),"
                f"{s.midterm}({s.midterm_percentage}),"
                f"{s.final_exam}({s.final_percentage}),"
                f"{s.attendance_lab}({s.attendance_lab_percentage}),"
                f"{s.coefficient}\n"
            )


def _parse_pct(part: str) -> tuple:
    if "(" in part:
        value_str, pct_str = part.split("(")
        return float(value_str), float(pct_str.rstrip(")"))
    return float(part), 0.0
