"""
PHẦN 1: PHÂN TÍCH INPUT/OUTPUT
* Input: Danh sách (List) các dict chứa thông tin sách từ cơ sở dữ liệu/bộ nhớ.
* Output: Một dict gồm:
  - "message": Thông báo trạng thái (Có hoặc không có sách sắp hết hàng).
  - "data": Danh sách các sách thỏa mãn điều kiện lọc.
* Điều kiện sắp hết hàng: Trường 'quantity' tồn tại, hợp lệ (>= 0) và có giá trị <= 5.

PHẦN 2: ĐỀ XUẤT GIẢI PHÁP DUYỆT VÀ LỌC DANH SÁCH
* Giải pháp 1: Sử dụng vòng lặp `for` truyền thống kết hợp câu lệnh điều kiện `if`.
* Giải pháp 2: Sử dụng `List Comprehension` viết gọn trên một dòng code.
* Giải pháp 3: Sử dụng hàm `filter()` kết hợp hàm ẩn danh `lambda`.


PHẦN 3: SO SÁNH VÀ LỰA CHỌN GIẢI PHÁP
| Tiêu chí                  | Vòng lặp for            | List comprehension    |
|---------------------------|-------------------------|-----------------------|
| Độ dễ hiểu                | Rất cao, tường minh     | Trung bình khá        |
| Độ ngắn gọn               | Thấp (tốn nhiều dòng)   | Cao (viết trên 1 dòng)|
| Dễ xử lý bẫy dữ liệu      | Rất dễ, tách biệt rõ ràng| Phức tạp, dễ rối mắt |
| Dễ bảo trì                | Dễ, dễ thêm logic mới   | Khó khi logic phình to|

=> LỰA CHỌN: Giải pháp 1 (Vòng lặp `for` truyền thống).
=> LÝ DO: Bài toán có nhiều bẫy dữ liệu phức tạp (thiếu trường, giá trị âm). Việc 
   dùng vòng lặp `for` giúp viết mã nguồn tường minh, dễ đặt các câu lệnh kiểm tra 
   lỗi độc lập và dễ mở rộng hoặc bảo trì sau này so với một dòng code phức tạp 
   của List Comprehension.

PHẦN 4: THIẾT KẾ CÁC BƯỚC XỬ LÝ (ALGORITHM FLOW)
1. Khởi tạo ứng dụng FastAPI.
2. Khai báo danh sách dữ liệu giả lập `books` (bao gồm cả các bẫy dữ liệu).
3. Định nghĩa endpoint `GET /books/low-stock`.
4. Tạo một danh sách rỗng `low_stock_books` để chứa kết quả.
5. Vòng lặp duyệt qua từng cuốn sách trong `books`:
   a. Kiểm tra nếu "quantity" không có trong sách -> Bỏ qua (continue).
   b. Kiểm tra nếu "quantity" < 0 -> Bỏ qua (continue).
   c. Kiểm tra nếu "quantity" <= 5 -> Thêm sách vào danh sách `low_stock_books`.
6. Kiểm tra danh sách kết quả `low_stock_books`:
   - Nếu rỗng: Trả về thông báo "Không có sách nào sắp hết hàng" và mảng data rỗng.
   - Nếu có phần tử: Trả về thông báo "Danh sách sách sắp hết hàng" cùng dữ liệu.
"""

from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
]


# PHẦN 5: TRIỂN KHAI CODE

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []
    
    # Duyệt qua từng cuốn sách trong danh sách
    for book in books:
        # Bẫy dữ liệu 1: Sách bị thiếu trường 'quantity' -> Bỏ qua
        if "quantity" not in book:
            continue
            
        # Bẫy dữ liệu 2: Sách có 'quantity' âm -> Dữ liệu không hợp lệ -> Bỏ qua
        if book["quantity"] < 0:
            continue
            
        # Quy tắc nghiệp vụ: Sách sắp hết hàng khi quantity <= 5
        if book["quantity"] <= 5:
            low_stock_books.append(book)
            
    # Kiểm tra nếu không có sách nào sắp hết hàng
    if not low_stock_books:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
        
    # Trả về kết quả nếu tìm thấy sách sắp hết hàng
    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }