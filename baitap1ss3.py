# Phân tích lỗi:
# Biến total_budget được khởi tạo = 0 bên trong vòng lặp.
# Mỗi lần lặp chạy lại, biến sẽ bị reset về 0 nên không thể cộng dồn.
# Vì vậy sau vòng lặp, total_budget chỉ còn giữ lương của nhân viên cuối cùng.

print("=== PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ===")

# Khởi tạo tổng tiền bên ngoài vòng lặp
total_budget = 0

# Vòng lặp nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)

    # Nhập mức lương
    salary = int(input("Nhập mức lương (VND): "))

    # Cộng dồn tiền lương
    total_budget = total_budget + salary

# Hiển thị kết quả cuối cùng
print("=> KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")