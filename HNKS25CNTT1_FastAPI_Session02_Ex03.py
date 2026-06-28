"""
Input: Danh sách students.

Output:
Trả về message và data chứa danh sách sinh viên có trạng thái active.
Nếu không có sinh viên đang học thì trả về data rỗng.

Điều kiện:
Sinh viên đang học là sinh viên có status bằng "active".

Các bước xử lý:
Tạo API GET /students/active.
Lọc các sinh viên có status là active.
Nếu không có sinh viên nào thì trả về thông báo không có sinh viên đang học.
Ngược lại trả về danh sách sinh viên đang học.
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students():
    active_students = [student for student in students if student["status"] == "active"]

    if not active_students:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }