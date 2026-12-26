from rich import print
from rich.panel import Panel
from rich.text import Text
from grades import Average_grade

print(Panel(Text("Enter grades:", justify="center")))
grade = [float(x) for x in input("> ").split()]
average = Average_grade(grade)

if average is None:
    message = "No grades entered"
else:
    message = f"Average: {average}"

print(Panel(Text(message, justify="center")))