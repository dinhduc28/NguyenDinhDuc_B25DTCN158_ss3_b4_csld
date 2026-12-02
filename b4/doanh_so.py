# ============================================================
# PHÂN TÍCH VÀ THIẾT KẾ - TGDĐ SALES BOARD CLI
# ============================================================
#
# Cấu trúc mỗi nhân viên:
# [mã nhân viên, họ tên, doanh số tháng]
#
# 1. XEM BẢNG DOANH SỐ
#
# Input:
# - Danh sách staff.
# - Cách xem: 1 hoặc 2.
#
# Output:
# - Cách 1: in theo đúng thứ tự trong bảng.
# - Cách 2: in theo doanh số giảm dần.
# - Nếu doanh số bằng nhau thì giữ thứ tự trong bảng.
#
# Bẫy:
# - Nếu bảng rỗng thì in:
#   Chưa có nhân viên nào.
# - Menu phụ sai thì main.py in:
#   Lựa chọn không hợp lệ.
#
# Xếp hạng:
# - Không dùng staff.sort() vì sort() thay đổi trực tiếp bảng gốc.
# - Dùng sorted(staff, key=...) để tạo danh sách mới.
# - sorted() không làm thay đổi thứ tự bảng gốc.
# - Khi doanh số bằng nhau, sorted() giữ thứ tự ban đầu
#   vì Python dùng sort ổn định (stable sort).
#
# Với n nhân viên:
# - Thời gian: O(n log n)
# - Bộ nhớ phụ: O(n)
#
#
# 2. CẬP NHẬT NHÂN VIÊN
#
# Input:
# - Mã nhân viên.
# - Nếu cập nhật doanh số: số doanh số đơn mới.
# - Nếu xóa: mã nhân viên cần xóa.
#
# Output:
# - Cộng doanh số nếu mã tồn tại.
# - Xóa nhân viên nếu mã tồn tại.
#
# Bẫy:
# - Mã không có:
#   Lỗi: Không có nhân viên <MÃ>
# - Doanh số không phải số nguyên dương:
#   Lỗi: Doanh số phải là số nguyên dương
#
# Nếu dữ liệu sai thì bảng giữ nguyên.
#
# Tìm nhân viên bằng cách duyệt danh sách.
# Thời gian: O(n)
# Bộ nhớ phụ: O(1)
#
#
# 3. CAO NHẤT VÀ THẤP NHẤT
#
# Input:
# - Danh sách nhân viên.
#
# Output:
# - Cao nhất: nhân viên có doanh số lớn nhất.
# - Thấp nhất: nhân viên có doanh số nhỏ nhất.
#
# Nếu có nhiều người bằng nhau thì lấy người đứng trước.
#
# Cách làm:
# - Duyệt danh sách đúng một lần.
# - Dùng hai biến best và worst.
# - Mỗi nhân viên được so sánh với best và worst.
# - Không dùng max(), min().
# - Không sắp xếp.
#
# Với n nhân viên:
# - Thời gian: O(n)
# - Bộ nhớ phụ: O(1)
#
# Nếu sắp xếp rồi lấy đầu/cuối:
# - Thời gian: O(n log n)
# - Bộ nhớ phụ có thể O(n) nếu dùng sorted().
#
# Vì vậy duyệt một lượt tốt hơn cho bài toán này.
#
#
# 4. THỐNG KÊ
#
# Input:
# - Chọn thống kê.
# - Nếu chọn KPI: nhập ngưỡng KPI.
#
# Output:
# - Số nhân viên có doanh số >= ngưỡng.
# - Hoặc doanh số trung bình với một chữ số thập phân.
#
# Ví dụ:
# Đạt KPI 100 triệu: 2/5 nhân viên.
#
# Doanh số trung bình:
# 104,0 triệu
#
# Bẫy:
# - Ngưỡng KPI không phải số nguyên dương:
#   Lỗi: Ngưỡng KPI phải là số nguyên dương
# - Nếu bảng rỗng:
#   Chưa có nhân viên nào.
#
# Độ phức tạp:
# - KPI: O(n)
# - Trung bình: O(n)
# - Bộ nhớ phụ: O(1)
#
#
# 5. BẢNG RỖNG
#
# Sau khi xóa hết nhân viên:
# - Chức năng 1: Chưa có nhân viên nào.
# - Chức năng 3: Chưa có nhân viên nào.
# - Chức năng 4: Chưa có nhân viên nào.
#
# Không thực hiện phép chia khi bảng rỗng.
#
#
# 6. MENU
#
# Menu chính sai:
# Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.
#
# Menu phụ sai:
# Lựa chọn không hợp lệ.
#
# Chương trình không dừng khi nhập sai.
#
#
# 7. TÁCH NGHIỆP VỤ VÀ GIAO DIỆN
#
# doanh_so.py:
# - Chỉ xử lý dữ liệu.
# - Không gọi input().
# - Không gọi print().
#
# main.py:
# - Nhận input từ người dùng.
# - Gọi các hàm nghiệp vụ.
# - In kết quả.
# - Điều khiển menu.
#
# ============================================================


SAMPLE_STAFF = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    return [staff[:] for staff in SAMPLE_STAFF]


def find_staff(staff_list, staff_id):
    for staff in staff_list:
        if staff[0] == staff_id:
            return staff
    return None


def is_positive_integer(value):
    try:
        number = int(value)
        return number > 0 and str(number) == str(value).strip()
    except (ValueError, TypeError):
        return False


def update_sales(staff_list, staff_id, sales):
    staff = find_staff(staff_list, staff_id)

    if staff is None:
        return False, f"Lỗi: Không có nhân viên {staff_id}"

    if not is_positive_integer(sales):
        return False, "Lỗi: Doanh số phải là số nguyên dương"

    staff[2] += int(sales)

    return True, f"Đã cập nhật doanh số. Doanh số mới: {staff[2]} triệu."


def remove_staff(staff_list, staff_id):
    staff = find_staff(staff_list, staff_id)

    if staff is None:
        return False, f"Lỗi: Không có nhân viên {staff_id}"

    staff_list.remove(staff)

    return True, f"Đã xóa nhân viên {staff_id}."


def rank_staff(staff_list):
    return sorted(
        staff_list,
        key=lambda staff: -staff[2]
    )


def best_and_worst(staff_list):
    if not staff_list:
        return None, None

    best = staff_list[0]
    worst = staff_list[0]

    for staff in staff_list[1:]:
        if staff[2] > best[2]:
            best = staff

        if staff[2] < worst[2]:
            worst = staff

    return best, worst


def count_kpi(staff_list, threshold):
    count = 0

    for staff in staff_list:
        if staff[2] >= threshold:
            count += 1

    return count


def average_sales(staff_list):
    if not staff_list:
        return None

    total = 0

    for staff in staff_list:
        total += staff[2]

    return total / len(staff_list)