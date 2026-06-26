# (1) Phân tích lỗi
# a. Trace luồng xử lý khi gọi /getStudents
# Client (Frontend hoặc Postman) gửi request:
# GET /getStudents
# FastAPI tìm endpoint:
# @app.get("/getStudents")
# Hàm get_students() được gọi:
# def get_students():
#     return "Danh sach sinh vien: " + str(students)
# Biến:
# students = ["An", "Binh", "Cuong"]

# được chuyển thành chuỗi bằng:

# str(students)

# Kết quả:

# "['An', 'Binh', 'Cuong']"
# Hàm trả về:
# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"
# FastAPI đóng gói thành JSON String:
# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"

# Frontend nhận được một chuỗi (string) thay vì một mảng JSON (JSON Array), nên không thể duyệt dữ liệu để hiển thị danh sách sinh viên.

# b. Vì sao FastAPI không nên trả về String trong API JSON?

# API REST thường trao đổi dữ liệu dưới dạng JSON.

# Khi trả về String:

# return "Danh sach sinh vien: " + str(students)

# Response sẽ là:

# "Danh sach sinh vien: ['An', 'Binh', 'Cuong']"

# Đây chỉ là một chuỗi văn bản.

# Frontend không thể xử lý như một mảng, ví dụ:

# data.forEach(...)

# hoặc

# data[0]

# vì data không phải là một mảng JSON.

# Nếu trả về:

# return students

# FastAPI sẽ tự động chuyển thành:

# [
#     "An",
#     "Binh",
#     "Cuong"
# ]

# Frontend có thể đọc và xử lý dữ liệu dễ dàng.

# c. Lỗi trong thiết kế REST Endpoint

# Endpoint hiện tại:

# /getStudents

# không tuân theo quy ước RESTful.

# Các lỗi gồm:

# Dùng động từ get trong URL.
# Viết theo kiểu camelCase (getStudents).
# URL chưa thể hiện rõ tài nguyên.

# Theo chuẩn REST:

# URL nên là danh từ.
# HTTP Method đã thể hiện hành động.

# Do đó:

# GET /students

# đã đủ ý nghĩa là lấy danh sách sinh viên.

# (2) Sửa lỗi
# Mã nguồn đúng
# from fastapi import FastAPI

# app = FastAPI()

# students = ["An", "Binh", "Cuong"]

# @app.get("/students")
# def get_students():
#     return students
# Response sau khi sửa

# Request:

# GET /students

# Response:

# [
#     "An",
#     "Binh",
#     "Cuong"
# ]

# FastAPI tự động chuyển danh sách Python (list) thành JSON Array nên không cần nối chuỗi (string concat).
