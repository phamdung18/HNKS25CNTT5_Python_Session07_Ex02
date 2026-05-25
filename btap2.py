#chuỗi string không thể thay đổi trực tiếp, phương thức .strip() không sửa chuỗi gốc, mà trả về một chuỗi mới đã được loại bỏ khoảng trắng
#Chuỗi giao dịch thực tế được phân tách bằng ký tự |
#Code cũ đang tách theo dấu -, trong dữ liệu:PYTHON-01 ,dấu - chỉ xuất hiện bên trong mã khóa học, không phải delimiter của toàn bộ giao dịch
#toàn bộ dữ liệu bị lệch logic
#vì nếu không .strip() từng phần tên sẽ có space thừa,trạng thái có khoảng trắng,chuyển số có thể lỗi


transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", f"{amount:,}", "VND")
print("Trạng thái:", status)