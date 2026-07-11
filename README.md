# GPA Calculator

Just do pip install -r requirements i was trying to lean docker
A Python GPA calculator supporting both **American** and **French** grading systems, with CLI and GUI (tkinter) interfaces.

## Features

- **CLI mode** - Interactive terminal-based grade entry and GPA computation
- **GUI mode** - Graphical interface with subject management (add/update/delete)
- **American system** - Weighted GPA based on quizzes, midterm, final exam, and attendance
- **French system** - Coefficient-based average with conversion to GPA scale
- **File I/O** - Load/save grades from `.txt` files (`grade.txt`, `french_grade.txt`)

## Requirements

- Python 3.10+
- `tkinter` (included with most Python installations)

## Running Locally

```bash
python main.py
```

Select `1` for CLI mode or `2` for GUI mode when prompted.

## File Format

### American system (`grade.txt`)

```
SubjectName,QuizAvg(QuizPct),Midterm(MidPct),Final(FinalPct),Attendance(AttPct),Coefficient
```

Example:
```
Calculus II,85(20),90(30),95(40),100(10),4
```

### French system (`french_grade.txt`)

```
SubjectName,AverageQuiz,Midterm,FinalExam,Coefficient
```

Example:
```
Mathématiques,15,12,14,5
```

## Docker

### Build the image

```bash
docker build -t gpa-calculator .
```

### Run in CLI mode (default)

```bash
docker run -it gpa-calculator
```

### Run in GUI mode (requires X11 forwarding)

Linux:
```bash
xhost +local:docker
docker run -it --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix gpa-calculator
```

Windows (with X server installed):
```bash
docker run -it --rm -e DISPLAY=host.docker.internal:0 gpa-calculator
```

### Persist grade files

Mount your local grade files into the container:

```bash
docker run -it -v "$(pwd)/grade.txt:/app/grade.txt" -v "$(pwd)/french_grade.txt:/app/french_grade.txt" gpa-calculator
```
