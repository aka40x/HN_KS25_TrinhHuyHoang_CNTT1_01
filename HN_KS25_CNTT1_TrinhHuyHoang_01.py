employees = [{
    "id": "NV001",
    "name": "Nguyen Van A",
    "base_salary": 400000,
    "work_days": 25,
    "bonus": 1500000,
    "total": 11500000
}]


def rank_salary(total):
    if total < 9000000:
        return "Thấp"
    elif total < 15000000:
        return "Trung bình"
    elif total < 30000000:
        return "Khá"
    else:
        return "Cao"


def show_employee(employee):
    if not employee:
        print("Danh sách hiện tại đang trống!")
        return

    print(f"{'ID':<8} | {'Tên nhân viên':<20} | {'Lương ngày':<15} | {'Ngày công':<10} | {'Phụ cấp':<10} | {'Tổng':<12} | {'Xếp loại'}")
    print("-" * 120)

    for i in employee:
        rank = rank_salary(i['total'])

        print(f"{i['id']:<8} | "
              f"{i['name']:<20} | "
              f"{i['base_salary']:<15} | "
              f"{i['work_days']:<10} | "
              f"{i['bonus']:<10} | "
              f"{i['total']:<12} | "
              f"{rank}")


def add_employee(employee):

    while True:
        employee_id = input("Vui lòng nhập mã nhân viên: ").strip()

        if not employee_id:
            print("Mã nhân viên không được để trống!")
            continue

        same = False

        for i in employee:
            if i['id'].upper() == employee_id.upper():
                same = True
                break

        if same:
            print("Mã nhân viên đã tồn tại!")
            continue

        break

    while True:
        employee_name = input("Vui lòng nhập tên nhân viên: ").strip()

        if not employee_name:
            print("Tên không được để trống!")
            continue

        break

    while True:
        try:
            employee_base_salary = int(input("Vui lòng nhập lương ngày cơ bản: "))

            if employee_base_salary <= 0:
                print("Lương phải lớn hơn 0")
                continue

            break

        except:
            print("Lương không hợp lệ")

    while True:
        try:
            employee_work_day = int(input("Vui lòng nhập ngày công: "))

            if employee_work_day < 0:
                print("Ngày công không hợp lệ")
                continue

            break

        except:
            print("Ngày công không hợp lệ")

    while True:
        try:
            employee_bonus = int(input("Vui lòng nhập phụ cấp: "))

            if employee_bonus < 0:
                print("Phụ cấp không hợp lệ")
                continue

            break

        except:
            print("Phụ cấp không hợp lệ")

    total = employee_base_salary * employee_work_day + employee_bonus

    new_employee = {
        'id': employee_id,
        'name': employee_name,
        'base_salary': employee_base_salary,
        'work_days': employee_work_day,
        'bonus': employee_bonus,
        'total': total
    }

    employee.append(new_employee)

    print("Thêm nhân viên thành công")


def update_employee(employee_list):

    if not employee_list:
        print("Danh sách đang trống!")
        return

    employee_id = input("Nhập mã nhân viên cần cập nhật: ").strip()

    found = None

    for employee in employee_list:
        if employee['id'].upper() == employee_id.upper():
            found = employee
            break

    if not found:
        print("Không tìm thấy nhân viên")
        return

    while True:
        try:
            employee_base_salary = int(input("Nhập lương mới: "))

            if employee_base_salary <= 0:
                print("Lương phải > 0")
                continue

            break

        except:
            print("Dữ liệu không hợp lệ")

    while True:
        try:
            employee_work_day = int(input("Nhập ngày công mới: "))

            if employee_work_day < 0:
                print("Ngày công không hợp lệ")
                continue

            break

        except:
            print("Dữ liệu không hợp lệ")

    while True:
        try:
            employee_bonus = int(input("Nhập phụ cấp mới: "))

            if employee_bonus < 0:
                print("Phụ cấp không hợp lệ")
                continue

            break

        except:
            print("Dữ liệu không hợp lệ")

    total = employee_base_salary * employee_work_day + employee_bonus

    found['base_salary'] = employee_base_salary
    found['work_days'] = employee_work_day
    found['bonus'] = employee_bonus
    found['total'] = total

    print("Cập nhật thành công")


def delete_employee(employee):

    if not employee:
        print("Danh sách đang trống!")
        return

    employee_id = input("Nhập mã nhân viên cần xóa: ").strip()

    found = None

    for i in employee:
        if i['id'].upper() == employee_id.upper():
            found = i
            break

    if not found:
        print("Không tìm thấy nhân viên")
        return

    employee.remove(found)

    print("Xóa thành công")


def find_employee(employee):

    if not employee:
        print("Danh sách đang trống!")
        return

    keyword = input("Nhập tên hoặc mã nhân viên: ").strip().lower()

    found = False

    for i in employee:

        if keyword in i['id'].lower() or keyword in i['name'].lower():

            rank = rank_salary(i['total'])

            print(f"{i['id']} - {i['name']} - {i['total']} - {rank}")

            found = True

    if not found:
        print("Không tìm thấy nhân viên")


def employee_stats(employee):

    if not employee:
        print("Danh sách đang trống!")
        return

    total_salary = 0

    low = 0
    medium = 0
    good = 0
    high = 0

    for i in employee:

        total_salary += i['total']

        rank = rank_salary(i['total'])

        if rank == "Thấp":
            low += 1
        elif rank == "Trung bình":
            medium += 1
        elif rank == "Khá":
            good += 1
        else:
            high += 1

    print(f"Tổng quỹ lương: {total_salary}")

    print(f"Số nhân viên thu nhập thấp: {low}")
    print(f"Số nhân viên thu nhập trung bình: {medium}")
    print(f"Số nhân viên thu nhập khá: {good}")
    print(f"Số nhân viên thu nhập cao: {high}")


while True:

    print("\n=== HỆ THỐNG QUẢN LÝ NHÂN VIÊN ===")
    print("1. Hiển thị danh sách nhân viên")
    print("2. Tiếp nhận nhân viên mới")
    print("3. Cập nhật thông tin và ngày công")
    print("4. Xóa nhân viên")
    print("5. Tìm kiếm nhân viên")
    print("6. Thống kê quỹ lương và nhân sự")
    print("7. Thoát chương trình")

    choice = input("Vui lòng nhập lựa chọn của bạn: ")

    if choice == "1":
        show_employee(employees)

    elif choice == "2":
        add_employee(employees)

    elif choice == "3":
        update_employee(employees)

    elif choice == "4":
        delete_employee(employees)

    elif choice == "5":
        find_employee(employees)

    elif choice == "6":
        employee_stats(employees)

    elif choice == "7":
        print("Đang thoát chương trình...")
        break

    else:
        print("Lựa chọn không hợp lệ")