import tkinter as tk
from tkinter import ttk, filedialog, messagebox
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


class GPAApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GPA Calculator")
        self.root.geometry("900x600")
        self.regular_subjects: List[Subject] = []
        self.french_subjects: List[FrenchSubject] = []
        self.reg_file = None
        self.fr_file = None
        self._build_ui()

    def _build_ui(self):
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Load Regular Subjects", command=self._load_regular)
        file_menu.add_command(label="Load French Subjects", command=self._load_french)
        file_menu.add_command(label="Save Regular Subjects", command=self._save_regular)
        file_menu.add_command(label="Save French Subjects", command=self._save_french)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)

        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        reg_tab = ttk.Frame(notebook)
        notebook.add(reg_tab, text="Regular Subjects")
        self._build_regular_tab(reg_tab)

        fr_tab = ttk.Frame(notebook)
        notebook.add(fr_tab, text="French Subjects")
        self._build_french_tab(fr_tab)

    def _build_regular_tab(self, parent):
        form = ttk.LabelFrame(parent, text="Subject Details", padding=10)
        form.pack(fill=tk.X, padx=5, pady=5)

        self.reg_entries = {}
        r = 0
        ttk.Label(form, text="Name:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["name"] = ttk.Entry(form, width=15)
        self.reg_entries["name"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Label(form, text="Coefficient:").grid(row=r, column=2, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["coef"] = ttk.Entry(form, width=8)
        self.reg_entries["coef"].grid(row=r, column=3, sticky=tk.W, padx=5, pady=2)

        r = 1
        ttk.Label(form, text="Quiz Grade:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["quiz"] = ttk.Entry(form, width=10)
        self.reg_entries["quiz"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Label(form, text="Quiz %:").grid(row=r, column=2, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["quiz_pct"] = ttk.Entry(form, width=8)
        self.reg_entries["quiz_pct"].grid(row=r, column=3, sticky=tk.W, padx=5, pady=2)

        r = 2
        ttk.Label(form, text="Midterm Grade:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["midterm"] = ttk.Entry(form, width=10)
        self.reg_entries["midterm"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Label(form, text="Midterm %:").grid(row=r, column=2, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["midterm_pct"] = ttk.Entry(form, width=8)
        self.reg_entries["midterm_pct"].grid(row=r, column=3, sticky=tk.W, padx=5, pady=2)

        r = 3
        ttk.Label(form, text="Final Grade:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["final"] = ttk.Entry(form, width=10)
        self.reg_entries["final"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Label(form, text="Final %:").grid(row=r, column=2, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["final_pct"] = ttk.Entry(form, width=8)
        self.reg_entries["final_pct"].grid(row=r, column=3, sticky=tk.W, padx=5, pady=2)

        r = 4
        ttk.Label(form, text="Attendance Grade:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["attendance"] = ttk.Entry(form, width=10)
        self.reg_entries["attendance"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Label(form, text="Attendance %:").grid(row=r, column=2, sticky=tk.W, padx=5, pady=2)
        self.reg_entries["attendance_pct"] = ttk.Entry(form, width=8)
        self.reg_entries["attendance_pct"].grid(row=r, column=3, sticky=tk.W, padx=5, pady=2)

        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Button(btn_frame, text="Add", command=self._reg_add).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Update", command=self._reg_update).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Delete", command=self._reg_delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Clear", command=self._reg_clear_form).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Calculate GPA", command=self._reg_calculate).pack(side=tk.RIGHT, padx=2)

        tree_frame = ttk.Frame(parent)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        columns = ("name", "quiz", "quiz_pct", "midterm", "mid_pct", "final", "final_pct", "attendance", "att_pct", "coef")
        self.reg_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=8)

        headings = [
            ("name", "Name", 100), ("quiz", "Quiz", 60), ("quiz_pct", "Quiz%", 60),
            ("midterm", "Midterm", 60), ("mid_pct", "Mid%", 60),
            ("final", "Final", 60), ("final_pct", "Final%", 60),
            ("attendance", "Attend", 60), ("att_pct", "Att%", 60), ("coef", "Coef", 50)
        ]
        for col, text, width in headings:
            self.reg_tree.heading(col, text=text)
            self.reg_tree.column(col, width=width)

        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.reg_tree.yview)
        self.reg_tree.configure(yscrollcommand=scrollbar.set)
        self.reg_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.reg_tree.bind("<<TreeviewSelect>>", self._reg_select)

        self.reg_gpa_label = ttk.Label(parent, text="GPA: --", font=("Arial", 14, "bold"))
        self.reg_gpa_label.pack(pady=5)

    def _build_french_tab(self, parent):
        form = ttk.LabelFrame(parent, text="Subject Details", padding=10)
        form.pack(fill=tk.X, padx=5, pady=5)

        self.fr_entries = {}
        r = 0
        ttk.Label(form, text="Name:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.fr_entries["name"] = ttk.Entry(form, width=15)
        self.fr_entries["name"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)
        ttk.Label(form, text="Coefficient:").grid(row=r, column=2, sticky=tk.W, padx=5, pady=2)
        self.fr_entries["coef"] = ttk.Entry(form, width=8)
        self.fr_entries["coef"].grid(row=r, column=3, sticky=tk.W, padx=5, pady=2)

        r = 1
        ttk.Label(form, text="Quiz Grade:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.fr_entries["quiz"] = ttk.Entry(form, width=10)
        self.fr_entries["quiz"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)

        r = 2
        ttk.Label(form, text="Midterm Grade:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.fr_entries["midterm"] = ttk.Entry(form, width=10)
        self.fr_entries["midterm"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)

        r = 3
        ttk.Label(form, text="Final Grade:").grid(row=r, column=0, sticky=tk.W, padx=5, pady=2)
        self.fr_entries["final"] = ttk.Entry(form, width=10)
        self.fr_entries["final"].grid(row=r, column=1, sticky=tk.W, padx=5, pady=2)

        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, padx=5, pady=5)
        ttk.Button(btn_frame, text="Add", command=self._fr_add).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Update", command=self._fr_update).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Delete", command=self._fr_delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Clear", command=self._fr_clear_form).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text="Calculate GPA", command=self._fr_calculate).pack(side=tk.RIGHT, padx=2)

        tree_frame = ttk.Frame(parent)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        columns = ("name", "quiz", "midterm", "final", "coef")
        self.fr_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=8)

        headings = [
            ("name", "Name", 120), ("quiz", "Quiz", 80),
            ("midterm", "Midterm", 80), ("final", "Final", 80), ("coef", "Coef", 60)
        ]
        for col, text, width in headings:
            self.fr_tree.heading(col, text=text)
            self.fr_tree.column(col, width=width)

        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=self.fr_tree.yview)
        self.fr_tree.configure(yscrollcommand=scrollbar.set)
        self.fr_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.fr_tree.bind("<<TreeviewSelect>>", self._fr_select)

        self.fr_gpa_label = ttk.Label(parent, text="GPA: --", font=("Arial", 14, "bold"))
        self.fr_gpa_label.pack(pady=5)

    def _reg_read_form(self) -> Subject | None:
        try:
            return Subject(
                name=self.reg_entries["name"].get(),
                average_quiz=float(self.reg_entries["quiz"].get()),
                midterm=float(self.reg_entries["midterm"].get()),
                final_exam=float(self.reg_entries["final"].get()),
                quiz_percentage=float(self.reg_entries["quiz_pct"].get()),
                midterm_percentage=float(self.reg_entries["midterm_pct"].get()),
                final_percentage=float(self.reg_entries["final_pct"].get()),
                attendance_lab=float(self.reg_entries["attendance"].get()),
                attendance_lab_percentage=float(self.reg_entries["attendance_pct"].get()),
                coefficient=int(self.reg_entries["coef"].get()),
            )
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers in all fields")
            return None

    def _fr_read_form(self) -> FrenchSubject | None:
        try:
            return FrenchSubject(
                name=self.fr_entries["name"].get(),
                average_quiz=float(self.fr_entries["quiz"].get()),
                midterm=float(self.fr_entries["midterm"].get()),
                final_exam=float(self.fr_entries["final"].get()),
                coefficient=int(self.fr_entries["coef"].get()),
            )
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numbers in all fields")
            return None

    def _reg_refresh_tree(self):
        for item in self.reg_tree.get_children():
            self.reg_tree.delete(item)
        for s in self.regular_subjects:
            self.reg_tree.insert("", tk.END, values=(
                s.name, s.average_quiz, s.quiz_percentage,
                s.midterm, s.midterm_percentage,
                s.final_exam, s.final_percentage,
                s.attendance_lab, s.attendance_lab_percentage,
                s.coefficient
            ))

    def _fr_refresh_tree(self):
        for item in self.fr_tree.get_children():
            self.fr_tree.delete(item)
        for s in self.french_subjects:
            self.fr_tree.insert("", tk.END, values=(
                s.name, s.average_quiz, s.midterm, s.final_exam, s.coefficient
            ))

    def _reg_clear_form(self):
        for entry in self.reg_entries.values():
            entry.delete(0, tk.END)

    def _fr_clear_form(self):
        for entry in self.fr_entries.values():
            entry.delete(0, tk.END)

    def _reg_add(self):
        s = self._reg_read_form()
        if s:
            self.regular_subjects.append(s)
            self._reg_refresh_tree()
            self._reg_clear_form()

    def _fr_add(self):
        s = self._fr_read_form()
        if s:
            self.french_subjects.append(s)
            self._fr_refresh_tree()
            self._fr_clear_form()

    def _reg_select(self, event):
        selection = self.reg_tree.selection()
        if not selection:
            return
        values = self.reg_tree.item(selection[0], "values")
        self._reg_clear_form()
        fields = ["name", "quiz", "quiz_pct", "midterm", "mid_pct", "final", "final_pct", "attendance", "att_pct", "coef"]
        for i, key in enumerate(fields):
            if i < len(values):
                self.reg_entries[key].insert(0, values[i])

    def _fr_select(self, event):
        selection = self.fr_tree.selection()
        if not selection:
            return
        values = self.fr_tree.item(selection[0], "values")
        self._fr_clear_form()
        fields = ["name", "quiz", "midterm", "final", "coef"]
        for i, key in enumerate(fields):
            if i < len(values):
                self.fr_entries[key].insert(0, values[i])

    def _reg_update(self):
        selection = self.reg_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Select a subject to update")
            return
        idx = self.reg_tree.index(selection[0])
        s = self._reg_read_form()
        if s:
            self.regular_subjects[idx] = s
            self._reg_refresh_tree()
            self._reg_clear_form()

    def _fr_update(self):
        selection = self.fr_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Select a subject to update")
            return
        idx = self.fr_tree.index(selection[0])
        s = self._fr_read_form()
        if s:
            self.french_subjects[idx] = s
            self._fr_refresh_tree()
            self._fr_clear_form()

    def _reg_delete(self):
        selection = self.reg_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Select a subject to delete")
            return
        idx = self.reg_tree.index(selection[0])
        del self.regular_subjects[idx]
        self._reg_refresh_tree()
        self._reg_clear_form()

    def _fr_delete(self):
        selection = self.fr_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Select a subject to delete")
            return
        idx = self.fr_tree.index(selection[0])
        del self.french_subjects[idx]
        self._fr_refresh_tree()
        self._fr_clear_form()

    def _reg_calculate(self):
        if not self.regular_subjects:
            messagebox.showinfo("Info", "No regular subjects to calculate GPA")
            return
        gpa = compute_gpa(self.regular_subjects)
        for s in self.regular_subjects:
            grade = final_score_computer(s)
            print(f"{s.name}: {grade:.2f} -> GPA: {grade_to_gpa(grade):.1f}")
        self.reg_gpa_label.config(text=f"GPA: {gpa:.2f}")
        messagebox.showinfo("GPA Result", f"Your GPA is: {gpa:.2f}")

    def _fr_calculate(self):
        if not self.french_subjects:
            messagebox.showinfo("Info", "No French subjects to calculate GPA")
            return
        gpa = compute_french_gpa(self.french_subjects)
        self.fr_gpa_label.config(text=f"GPA: {gpa:.2f}")
        messagebox.showinfo("GPA Result", f"Your GPA is: {gpa:.2f}")

    def _load_regular(self):
        filename = filedialog.askopenfilename(
            title="Load Regular Subjects",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            try:
                self.regular_subjects = load_subjects_from_file(filename)
                self._reg_refresh_tree()
                self.reg_file = filename
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {e}")

    def _load_french(self):
        filename = filedialog.askopenfilename(
            title="Load French Subjects",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            try:
                self.french_subjects = load_french_subjects_from_file(filename)
                self._fr_refresh_tree()
                self.fr_file = filename
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {e}")

    def _save_regular(self):
        if not self.regular_subjects:
            messagebox.showinfo("Info", "No regular subjects to save")
            return
        filename = filedialog.asksaveasfilename(
            title="Save Regular Subjects",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            try:
                save_subjects_to_file(filename, self.regular_subjects)
                self.reg_file = filename
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {e}")

    def _save_french(self):
        if not self.french_subjects:
            messagebox.showinfo("Info", "No French subjects to save")
            return
        filename = filedialog.asksaveasfilename(
            title="Save French Subjects",
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("CSV files", "*.csv"), ("All files", "*.*")]
        )
        if filename:
            try:
                save_french_subjects_to_file(filename, self.french_subjects)
                self.fr_file = filename
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save file: {e}")


def compute_french_gpa(subjects: List[FrenchSubject]) -> float:
    total_gpa = 0.0
    total_coefficient = 0
    for s in subjects:
        avg = (s.average_quiz + s.midterm + s.final_exam) / 3.0
        gpa = grade_to_gpa(avg)
        total_gpa += gpa * s.coefficient
        total_coefficient += s.coefficient
    return total_gpa / total_coefficient if total_coefficient > 0 else 0.0


def save_french_subjects_to_file(filename: str, subjects: List[FrenchSubject]) -> None:
    with open(filename, "w") as f:
        for s in subjects:
            f.write(f"{s.name},{s.average_quiz},{s.midterm},{s.final_exam},{s.coefficient}\n")


if __name__ == "__main__":
    root = tk.Tk()
    app = GPAApp(root)
    root.mainloop()
