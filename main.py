# Chuỗi giao dịch ban đầu của hệ thống
transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# strip() KHÔNG thay đổi trực tiếp chuỗi gốc
# vì string trong Python là immutable (không thể sửa trực tiếp)
# nên phải gán lại kết quả sau khi strip()
transaction = transaction.strip()

# Chuỗi giao dịch được phân tách bằng dấu |
# nên phải dùng split("|")
# Nếu dùng split("-") sẽ sai vì dấu - chỉ nằm trong mã khóa học PYTHON-01
parts = transaction.split("|")

# Sau khi split("|"), dữ liệu vẫn còn khoảng trắng dư
# nên cần strip() riêng từng phần tử

# parts[0] là tên học viên
# title() dùng để chuẩn hóa viết hoa chữ cái đầu
student_name = parts[0].strip().title()

# parts[1] là mã khóa học
course_code = parts[1].strip()

# parts[2] là số tiền
# dữ liệu sau khi tách vẫn là string
# cần chuyển sang int để format tiền bằng dấu phẩy
amount = int(parts[2].strip())

# parts[3] là trạng thái thanh toán
# upper() dùng để chuyển thành chữ in hoa
status = parts[3].strip().upper()

# Hiển thị báo cáo giao dịch
print("Học viên:", student_name)
print("Khóa học:", course_code)

# :, dùng để thêm dấu phẩy phân cách hàng nghìn
print("Số tiền:", f"{amount:,} VND")

print("Trạng thái:", status)