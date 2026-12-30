# Part A: Create a file and write student information

students = [
    "Ali, 18\n",
    "Sara, 19.5\n",
    "Reza, 16\n",
    "Mina, 20\n"
]

try:
    with open("grades.txt", "w", encoding="utf-8") as file:
        file.writelines(students)

    print("Student information saved successfully.")

except OSError as error:
    print("Error while writing to the file:", error)


# Part B: Read the file and display student names

try:
    with open("grades.txt", "r", encoding="utf-8") as file:
        lines = file.readlines()

    print("\nStudent Names:")

    for line in lines:
        name, grade = line.strip().split(",", 1)
        print(name.strip())

except OSError as error:
    print("Error while opening or reading the file:", error)

except ValueError:
    print("Error: Invalid data format in the file.")
