import csv

def register_student(inventory, id, name, age, course, status):
    student = {"id": int(id), "name": name, "age": int(age), "course": course, "status": status}
    inventory.append(id, name, age, course, status)
    print(f"ID '{id}' added successfully.")
    print(f"Name '{name}' added successfully.")
    print(f"Age '{age}' added successfully.")
    print(f"Course '{course}' added successfully.")
    print(f"Status '{status}' added successfully.")

def show_inventory(inventory):
    print("\n" + "-" * 55)
    print("               INVENTORY")
    print("-" * 55)
    if not inventory:
        print("The inventory is empty.")
    else:
        for p in inventory:
            print(f"ID: {p['ID']}"
                  f"Name: {p['name']}"
                  f"Age: {p['age']}" 
                  f"Course: {p['course']}"
                  f"Status: {p['status']}")
    print("-" * 55)

def search_student(inventory, id, name, age, course, status):

    for student in inventory:
        if student["ID"].lower() == id.lower():
            return student
        else:
            if student["name"].lower() == name.lower():
                return student
    return None

def update_student(inventory, id, name, new_age=None, new_course=None, new_status=None):
    student = search_student(inventory, name, id)
    if student is None:
        print(f"Student '{id}' not found.")
        return False
    if student is None:
        print(f"'{name}' not found.")
        return False

    if new_age is not None:
        student["age"] = float(new_age)
    if new_course is not None:
        student["course"] = float(new_course)
    if new_status is not None:
        student["status"] = float(new_status)

    print(f"The age of '{name}' was updated successfully.")
    print(f"The course of '{name}' was updated successfully.")
    print(f"The status of '{name}' was updated successfully.")
    return True

def delete_student(inventory, name, id):
    student = search_student(inventory, name, id)
    if student is None:
        print(f"Student '{name}' was not found.")
        return False

    if student is None:
        print(f"Student with ID '{id}' was not found.")
        return False

    inventory.remove(student)
    print(f"The student '{name}' was deleted successfully.")
    return True

def save_csv(inventory, path, include_header=True):
    if not inventory:
        print("The inventory is empty. Nothing to save.")
        return

    try:
        with open(path, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if include_header:
                writer.writerow(["name", "id", "age", "course", "status"])
            for student in inventory:
                writer.writerow([student["name"],
                                 student["id"],
                                 student["age"],
                                 student["course"],
                                 student["status"]])
        print(f"Inventory saved in {path}")
    except PermissionError:
        print(f"Error: no permission to write to '{path}'.")
    except OSError as e:
        print(f"Error saving file: {e}")

def main():
    print("=" * 55)
    print("  WELCOME TO THE STUDENT DATA SYSTEM")
    print("=" * 55)

if __name__ == "__main__":
    main()
