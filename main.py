"""
student_id 1: SV001, course_id: 1 
Kết quả hiện tại: vẫn tạo thành công sv
Kết quả mong muốn: hệ thống từ chối và trả về rằng sv đã đki
Lỗi phát hiện: API ko hề kiểm tra sự trùng lặp trước khi append

student_id 2: SV003, course_id: 2 
Kết quả hiện tại: vẫn tạo thành công 
Kết quả mong muốn: Hệ thống tạo thành công và trả về 201 Created
Lỗi phát hiện API : Sai HTTP khi tạo dữ liệu
"""

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int
@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    
    for item in enrollments:
        if item["student_id"] == enrollment.student_id and item["course_id"] == enrollment.course_id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Học viên này đã đăng ký khóa học này trước đó rồi."
            )
            
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    
    enrollments.append(new_enrollment)
    
    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }