# ============================================================
# PHÂN TÍCH LUỒNG CHƯƠNG TRÌNH
# ============================================================
#
# Bắt đầu:
# 1. Gọi make_staff() để tạo bảng doanh số.
# 2. Hiển thị menu chính.
# 3. Nhận lựa chọn.
#
# Chọn 1:
# - Hiển thị menu phụ.
# - 1: xem theo thứ tự bảng.
# - 2: dùng sorted() để tạo bảng xếp hạng mới.
# - Không làm thay đổi bảng gốc.
#
# Chọn 2:
# - Hiển thị menu phụ.
# - 1: nhập mã và doanh số đơn mới rồi cộng vào nhân viên.
# - 2: nhập mã rồi xóa nhân viên.
#
# Chọn 3:
# - Gọi best_and_worst().
# - Hàm này duyệt đúng một vòng.
# - Không sort(), max(), min().
#
# Chọn 4:
# - Hiển thị menu phụ.
# - 1: nhập KPI và đếm số người đạt.
# - 2: tính doanh số trung bình.
#
# Chọn 5:
# - In thông báo kết thúc.
#
# Nếu nhập sai:
# - Menu chính: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.
# - Menu phụ: Lựa chọn không hợp lệ.
#
# Không có thao tác sai nào làm chương trình dừng.
# ============================================================


from doanh_so import (
    make_staff,
    find_staff,
    update_sales,
    remove_staff,
    rank_staff,
    best_and_worst,
    count_kpi,
    average_sales,
    is_positive_integer
)


def print_staff(staff_list):
    for index, staff in enumerate(staff_list, start=1):
        print(
            f"{index}. {staff[0]} | {staff[1]} | "
            f"{staff[2]} triệu"
        )


def show_sales_board(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        print_staff(staff_list)

    elif choice == "2":
        ranked_staff = rank_staff(staff_list)
        print_staff(ranked_staff)

    else:
        print("Lựa chọn không hợp lệ.")


def handle_update(staff_list):
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên")
    choice = input("Chọn thao tác: ").strip()

    if choice == "1":
        staff_id = input("Mã nhân viên: ").strip()
        sales = input("Doanh số đơn mới (triệu): ")

        success, message = update_sales(
            staff_list,
            staff_id,
            sales
        )

        print(message)

    elif choice == "2":
        staff_id = input("Mã nhân viên: ").strip()

        success, message = remove_staff(
            staff_list,
            staff_id
        )

        print(message)

    else:
        print("Lựa chọn không hợp lệ.")


def show_best_and_worst(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    best, worst = best_and_worst(staff_list)

    print(
        f"Cao nhất: {best[0]} | {best[1]} | "
        f"{best[2]} triệu"
    )

    print(
        f"Thấp nhất: {worst[0]} | {worst[1]} | "
        f"{worst[2]} triệu"
    )


def show_statistics(staff_list):
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    choice = input("Chọn thống kê: ").strip()

    if choice == "1":
        threshold = input("Ngưỡng KPI (triệu): ")

        if not is_positive_integer(threshold):
            print("Lỗi: Ngưỡng KPI phải là số nguyên dương")
            return

        threshold = int(threshold)
        count = count_kpi(staff_list, threshold)

        print(
            f"Đạt KPI {threshold} triệu: "
            f"{count}/{len(staff_list)} nhân viên."
        )

    elif choice == "2":
        average = average_sales(staff_list)
        print(f"Doanh số trung bình: {average:.1f} triệu".replace(".", ","))

    else:
        print("Lựa chọn không hợp lệ.")


def print_menu():
    print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def main():
    staff_list = make_staff()

    while True:
        print_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_sales_board(staff_list)

        elif choice == "2":
            handle_update(staff_list)

        elif choice == "3":
            show_best_and_worst(staff_list)

        elif choice == "4":
            show_statistics(staff_list)

        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()