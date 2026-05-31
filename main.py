# PHÂN TÍCH BÀI TOÁN 

# 1. Input:
# - n: số lượng phiếu đăng ký (int)
# - Mỗi phiếu dạng chuỗi:
#   Họ tên | Khóa học | Mã học viên | Email

# 2. Output:
# - Dữ liệu đã được chuẩn hóa:
#   + Họ tên: Title Case
#   + Khóa học: Title Case
#   + Mã học viên: UPPERCASE
#   + Email: lowercase
#   + Mã xác nhận: MAHV_KHOA-HOC

# 3. Edge cases:
# - n <= 0 → báo lỗi và dừng
# - Không đủ 4 phần sau split → bỏ qua
# - Email không có '@' → bỏ qua
# - Mã học viên < 5 ký tự → bỏ qua

# 4. Các bước xử lý:
# - Nhập n
# - Lặp n lần:
#   + Tách chuỗi theo '|'
#   + Chuẩn hóa dữ liệu
#   + Kiểm tra hợp lệ
#   + In kết quả nếu đúng

def normalize_name(name):
    return name.strip().lower().title()


def normalize_course(course):
    return course.strip().lower().title()


def normalize_student_id(student_id):
    return student_id.strip().upper()


def normalize_email(email):
    return email.strip().lower()


def create_confirmation_code(student_id, course):
    course_code = course.strip().upper().replace(" ", "-")
    return f"{student_id}_{course_code}"


def process_registration(data):
    parts = data.split("|")

    if len(parts) != 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        return

    name = normalize_name(parts[0])
    course = normalize_course(parts[1])
    student_id = normalize_student_id(parts[2])
    email = normalize_email(parts[3])

    if "@" not in email:
        print("Email không hợp lệ. Bỏ qua phiếu này")
        return

    if len(student_id) < 5:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        return

    print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f"Học viên: {name}")
    print(f"Khóa học: {course}")
    print(f"Mã học viên: {student_id}")
    print(f"Email: {email}")
    print(f"Mã xác nhận: {create_confirmation_code(student_id, course)}")


def main():
    try:
        n = int(input())

        if n <= 0:
            print("Số lượng phiếu đăng ký không hợp lệ")
            return

        for _ in range(n):
            data = input().strip()
            process_registration(data)

    except ValueError:
        print("Dữ liệu đầu vào không hợp lệ")


if __name__ == "__main__":
    main()