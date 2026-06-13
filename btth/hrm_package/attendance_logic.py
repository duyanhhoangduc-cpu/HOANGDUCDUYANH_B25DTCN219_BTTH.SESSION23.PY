def clock_in(attendance_book):
    emp_id = input("Nhập mã nhân viên: ").strip()

    for employee in attendance_book:
        if employee["id"] == emp_id:
            print("Lỗi: Mã nhân viên đã tồn tại!")
            return

    name = input("Nhập tên nhân viên: ").strip()
    clock_in_time = input("Nhập giờ vào (HH:MM): ").strip()

    new_employee = {
        "id": emp_id,
        "name": name,
        "times": (clock_in_time, None)
    }

    attendance_book.append(new_employee)

    print(
        f"Thành công: Đã ghi nhận {emp_id} chấm công vào lúc {clock_in_time}!"
    )


def clock_out(attendance_book):
    emp_id = input("Nhập mã nhân viên: ").strip()
    clock_out_time = input("Nhập giờ ra (HH:MM): ").strip()

    for employee in attendance_book:

        if employee["id"] == emp_id:

            old_clock_in = employee["times"][0]

            employee["times"] = (
                old_clock_in,
                clock_out_time
            )

            print(
                f"Thành công: {emp_id} đã chấm công ra lúc {clock_out_time}"
            )
            return

    print("Không tìm thấy nhân viên!")