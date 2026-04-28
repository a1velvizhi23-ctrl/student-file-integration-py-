FILE_NAME = "students.txt"

# Add student
def add_student(name, age, course):
    with open(FILE_NAME, "a") as f:
        f.write(name + "," + age + "," + course + "\n")


# View students
def view_students():
    try:
        with open(FILE_NAME, "r") as f:
            data = f.readlines()

            if len(data) == 0:
                print("No records found")
                return

            print("\nStudent Records:")
            for line in data:
                name, age, course = line.strip().split(",")
                print(name, age, course)

    except FileNotFoundError:
        print("File not found")


# Search student
def search_student(name_to_find):
    try:
        with open(FILE_NAME, "r") as f:
            found = False
            for line in f:
                name, age, course = line.strip().split(",")
                if name.lower() == name_to_find.lower():
                    print("\nStudent Found:")
                    print(name, age, course)
                    found = True

            if not found:
                print("\nStudent not found")

    except FileNotFoundError:
        print("File not found")


# Main function (NO input)
def main():
    print("Adding Students...\n")

    add_student("Arun", "20", "Python")
    add_student("Priya", "21", "AI")

    print("Displaying Students...")
    view_students()

    print("\nSearching Student...")
    search_student("Arun")


# Run program
main()
 
 

 
 