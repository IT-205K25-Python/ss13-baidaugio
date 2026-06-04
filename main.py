
max_id_length = 'ID'
max_name_length = "TÊN NHÂN VIÊN"
max_salary_length = "MỨC LƯƠNG"

staff_list = [
    {
        'id': 101,
        'name': 'Trung',
        'salary': 20000
    }
]
current_id = len(staff_list)
while True:
    print("==========================================")
    print(f"{'QUẢN LÝ NHÂN SỰ - STAFF MANAGER':^40}")
    print("==========================================")
    print(f"{'1. Thêm mới nhân viên':<40}")
    print(f"{'2. Danh sách nhân viên':<40}")
    print(f"{'3. Xóa nhân viên khỏi hệ thống':<40}")
    print("==========================================")

    choice = int(input("Mời bạn nhập chức năng muốn dùng: "))
    match choice:
        case 1:
            id = 101

            if current_id == 0:
                id = 101
            else:
                id += 1
            
            while True:   
                name = input("Nhập tên nhân viên: ")
                if(name == ""):
                    print("Tên nhân viên không được để trống")
                else:
                    break

            while True:   
                salary = float(input("Nhập lương của nhân viên: "))
                if(salary == "" or salary < 0):
                    print("Lương nhân viên không hợp lệ")
                else:
                    break

            new_staff = {
                'id': id,
                'name': name,
                'salary': salary
            }

            staff_list.append(new_staff)
            print(f"Thêm nhân viên thành công! ID: {id}")
        case 2:
            print(staff_list)

            header = f"{'ID':<{max_id_length}} | {'TÊN NHÂN VIÊN':<{max_name_length}} | {'MỨC LƯƠNG':<{max_salary_length}}"
            print(header)
            print("-"*len(header))
            for i in range(len(staff_list) ):
                print(f"{staff_list[i]['id']:<{max_id_length}} | {staff_list[i]['name']:<{max_name_length}} | {staff_list[i]['salary']:<{max_salary_length}}")
        case 3:
            id_delete = input("Nhập id muốn xóa: ")
            for i in range(len(staff_list) - 1):
                if(staff_list[i]['id'] == id_delete):
                    del staff_list[i]['id']
                    print(f"Đã xóa nhân viên ID {id_delete} thành công!")
                    break

            print("Không tìm thấy nhân viên để xóa!")
        case 4:
            print("Thoát chương trình")
            break
        case _:
            print("Vui lòng chọn chức năng (1-4)")
