# Phân tích Input/Output

# Input
# Họ tên bệnh nhân (string)
# Tuổi bệnh nhân (int)
# Output
# Phiếu khám gồm:
# Họ tên
# Tuổi
# Kết quả phân luồng

# Hoặc báo lỗi nếu dữ liệu không hợp lệ.


# Giải pháp
# Dùng:

# if-elif-else
# Toán tử or
# strip() để kiểm tra tên rỗng

# Quy tắc:

# < 6 tuổi → Bệnh nhi
# >= 80 tuổi → Người cao tuổi
# Còn lại → Khám thường

# Kiểm tra lỗi:

# Tên rỗng
# Tuổi < 0 hoặc > 150



# Pseudocode
# Nhập tên và tuổi

# Nếu tên rỗng hoặc tuổi không hợp lệ
#     In lỗi
# Ngược lại
#     Nếu tuổi < 6
#         Bệnh nhi
#     elif tuổi >= 80
#         Người cao tuổi
#     else
#         Khám thường

#     In phiếu khám


# Python code

print("--- HỆ THỐNG PHÂN LUỒNG ---")

name = input("Nhập họ tên: ")
age = int(input("Nhập tuổi: "))

# Kiểm tra lỗi
if name.strip() == "" or age < 0 or age > 150:
    print("LỖI: Dữ liệu không hợp lệ!")
else:
    # Phân luồng
    if age < 6:
        result = "ƯU TIÊN: Bệnh nhi"

    elif age >= 80:
        result = "ƯU TIÊN: Người cao tuổi"

    else:
        result = "KHÁM THƯỜNG"

    # In phiếu khám
    print("\n--- PHIẾU KHÁM ---")
    print("Họ tên:", name)
    print("Tuổi:", age)
    print("Kết quả:", result)