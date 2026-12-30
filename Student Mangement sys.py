stu_info = []
def print_menu():
    print('=' * 30)
    print('Student Management System V10.0')
    print('1. Add Student Information')
    print('2. Delete Student Information')
    print('3. Edit Student Information')
    print('4. Query all student information')
    print('0. Exit the system')
    print('=' * 30)

def add_stu_info():
    new_name = input("Please enter the new student's name: ")

    new_sex = input("Please enter the new student's gender (M/F): ")

    new_phone = input("Please enter the new student's phone number: ")

    new_info = dict()
    new_info['name'] = new_name
    new_info['sex'] = new_sex
    new_info['phone'] = new_phone

    stu_info.append(new_info)
    print("Added successfully!")

def del_stu_info(student):
    if len(student) == 0:
        print("The student information table is empty.")
        return

    try:
        del_num = int(input('Please enter the ID number to delete: ')) - 1
        student.pop(del_num)
        print("Deleted successfully!")
    except (ValueError, IndexError):
        print("Invalid student ID. Please try again.")


def modify_stu_info():
    if len(stu_info) != 0:
        try:
            stu_id = int(input('Please enter the student ID to modify: '))
            index = stu_id - 1

            if index < 0 or index >= len(stu_info):
                print("Invalid student ID.")
                return

            new_name = input("Please enter the student's new name: ")
            new_sex = input("Please enter the student's new gender (M/F): ")
            new_phone = input("Please enter the student's new phone number: ")

            stu_info[index]['name'] = new_name
            stu_info[index]['sex'] = new_sex
            stu_info[index]['phone'] = new_phone

            print("Modified successfully!")
        except ValueError:
            print("Please enter a valid student ID.")
    else:
        print('The student information table is empty.')


def show_stu_info():
    if len(stu_info) == 0:
        print("No student information found.")
        return

    print('Student information is as follows: ')
    print('=' * 50)
    print('No.      Name        Gender      Phone Number')

    i = 1
    for temp_info in stu_info:
        print("%-8d %-12s %-12s %s" %
              (i, temp_info['name'], temp_info['sex'], temp_info['phone']))
        i += 1


def main():
    while True:
        print_menu()
        key = input("Please enter the number corresponding to the function: ")

        if key == '1':
            add_stu_info()

        elif key == '2':
            del_stu_info(stu_info)

        elif key == '3':
            modify_stu_info()

        elif key == '4':
            show_stu_info()

        elif key == '0':
            quit_confirm = input("Are you sure you want to exit? (yes/no): ").lower()

            if quit_confirm == 'yes':
                print("Thank you for using this program!")
                break
            elif quit_confirm == 'no':
                continue
            else:
                print("Invalid input, please try again!")

        else:
            print("Invalid menu choice. Please try again!")

if __name__ == '__main__':
    main()