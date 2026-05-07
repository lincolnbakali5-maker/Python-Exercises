students = {}

def add_student():

    while True:

        name = input("Student name: ")
        subject = input("Subject: ")

        scores = input("Enter Scores (comma-separated): ").split(',')
        scores = [int(s) for s in scores]

        average = sum(scores) / len(scores)

        students[name] = {
            "subject": subject,
            "scores": scores,
            "average": average,
        }

        print(f"Added {name}")

        choice = input("Add another student? (yes/no): ")

        if choice.lower() != "yes":
            break


add_student()


def find_student():

    name = input("Enter student name to search: ")

    if name in students:
        print(f"{name}'s record:")
        print(students[name])

    else:
        print(f"{name} not found!")


find_student()

