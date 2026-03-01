n = int(input("Введите количество студентов: "))

students = {}

for i in range(n):
    name = input(f"Имя студента {i+1}: ")
    grade = int(input(f"Оценка: "))
    students[name] = grade

total = 0
for grade in students.values():
    total += grade
average = total / n
print(f"\nСредний балл: {average:.2f}")

print("Студенты с оценкой выше среднего:")
for name, grade in students.items():
    if grade > average:
        print(f"  {name} - {grade}")