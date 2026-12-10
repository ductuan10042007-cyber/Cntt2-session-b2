
# PHÂN TÍCH – VIETTEL POST WAITING LINE CLI

## 1. Mục tiêu

Xây dựng chương trình quản lý hàng chờ nhận hàng Viettel Post bằng danh sách liên kết đơn.

Danh sách có ba thuộc tính chính:

- head: node đầu tiên, khách được gọi tiếp theo.
- tail: node cuối cùng, vị trí cấp số mới.
- size: số khách hiện đang chờ.
- total_issued: tổng số lượt đã cấp, không giảm khi khách được gọi hoặc bỏ về.

## 2. Input và Output

### Chức năng 1: Xem hàng chờ

Input: Không có.

Output:
- Chuỗi danh sách từ head đến tail.
- Số lượng khách đang chờ.

Trường hợp rỗng:
None
Đang chờ: 0 khách

### Chức năng 2: Lấy số

Input: Không có.

Xử lý:
- Tăng số lượt đã cấp.
- Tạo mã VP theo định dạng VP001, VP002...
- Thêm node mới vào tail.
- Tăng size.

Output:
Đã cấp số VP005. Phía trước có 4 khách.

### Chức năng 3: Gọi khách tiếp theo

Input: Không có.

Xử lý:
- Xóa node head.
- Cập nhật head sang node tiếp theo.
- Giảm size.
- Nếu danh sách trở thành rỗng, cập nhật tail = None.

Output khi thành công:
Mời khách số VP001 đến quầy.

Output khi rỗng:
Không còn khách trong hàng chờ.

### Chức năng 4: Tra vị trí

Input: Mã số khách.

Xử lý:
- Chuẩn hóa mã bằng strip và upper.
- Kiểm tra định dạng.
- Duyệt từ head, vị trí bắt đầu từ 1.

Output:
VP003 đang ở vị trí 2, còn 1 khách phía trước.

### Chức năng 5: Khách bỏ về

Input: Mã số khách.

Xử lý:
- Chuẩn hóa và kiểm tra mã.
- Tìm node cần xóa.
- Nối node trước với node sau.
- Nếu xóa tail, cập nhật tail về node trước.
- Nếu xóa head, cập nhật head.
- Giảm size.

### Chức năng 6: Thoát

Input: Lựa chọn 6.

Output:
Đã thoát chương trình.

## 3. Luồng chương trình

1. Tạo hàng chờ bằng make_line().
2. Khởi tạo bốn khách VP001 đến VP004.
3. Hiển thị menu.
4. Nhận lựa chọn từ người dùng.
5. Gọi chức năng tương ứng.
6. Nếu nhập sai, thông báo và hiển thị lại menu.
7. Nếu chọn 6, kết thúc chương trình.

## 4. Sơ đồ liên kết

### Ban đầu

head
 |
 v
VP001 -> VP002 -> VP003 -> VP004 -> None
                                      ^
                                      |
                                     tail

size = 4

### Sau khi gọi khách VP001

head
 |
 v
VP002 -> VP003 -> VP004 -> None
                            ^
                            |
                           tail

size = 3

### Sau khi cấp số VP005

head
 |
 v
VP002 -> VP003 -> VP004 -> VP005 -> None
                                     ^
                                     |
                                    tail

size = 4

### Sau khi khách cuối VP005 bỏ về

head
 |
 v
VP002 -> VP003 -> VP004 -> None
                            ^
                            |
                           tail

size = 3

tail phải được cập nhật về VP004. Nếu không, lần thêm tiếp theo có thể làm mất liên kết của hàng chờ.

## 5. Trường hợp biên của remove_first

| Trường hợp | Kết quả mong đợi |
|---|---|
| Danh sách rỗng | Ném IndexError đúng thông báo |
| Một node | Xóa node, head và tail bằng None |
| Nhiều node | Xóa head, head chuyển sang node kế |
| Sau khi xóa còn một node | head và tail cùng trỏ node còn lại |

## 6. Trường hợp biên của remove

| Trường hợp | Kết quả mong đợi |
|---|---|
| Danh sách rỗng | Trả False |
| Một node, tìm thấy | Xóa node, head và tail bằng None |
| Một node, không tìm thấy | Trả False |
| Xóa head | Cập nhật head |
| Xóa tail | Cập nhật tail về node trước |
| Xóa node giữa | Nối node trước với node sau |
| Không có mã cần xóa | Trả False, không thay đổi danh sách |

## 7. Big-O

| Phương thức | Độ phức tạp | Giải thích |
|---|---|---|
| append | O(1) | Thêm node qua tail |
| remove_first | O(1) | Xóa node head |
| remove | O(n) | Có thể phải duyệt toàn bộ danh sách |
| find_position | O(n) | Tìm kiếm tuần tự |
| get_number | O(1) | Tạo mã và thêm node cuối |
| to_text | O(n) | Duyệt toàn bộ danh sách |
| make_line | O(1) | Tạo cố định bốn node |

## 8. Các bẫy đã xử lý

### Bẫy 1: Xóa khách cuối

Khi xóa tail, phải cập nhật tail = previous.

### Bẫy 2: Gọi hết khách

Khi xóa node cuối cùng, phải đặt cả head và tail bằng None.

### Bẫy 3: Gọi khách khi hàng rỗng

remove_first ném IndexError. Chương trình menu bắt lỗi và hiển thị thông báo, không bị dừng.

### Bẫy 4: Nhập sai

- Mã được chuẩn hóa bằng upper().
- Mã sai định dạng được thông báo.
- Mã không có trong hàng được thông báo.
- Lựa chọn menu ngoài 1 đến 6 được thông báo.
- Chương trình tiếp tục chạy sau lỗi nhập.

## 9. Kết luận

Danh sách liên kết đơn phù hợp với hàng chờ vì thêm khách ở cuối và gọi khách ở đầu đều có độ phức tạp O(1).

Việc cập nhật tail khi xóa khách cuối và cập nhật cả head, tail khi hàng trở nên rỗng là hai điều kiện quan trọng để tránh mất liên kết.
