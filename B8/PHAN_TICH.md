# Bài 8 - Kiểm tra voucher Lazada: phân tích và thiết kế

## 1. Input / Output

| Chức năng | Nhập vào | In ra khi hợp lệ | Các trường hợp báo lỗi |
|---|---|---|---|
| 1. Xem lô | Chọn 1 (toàn bộ) hoặc 2 (k voucher gần nhất, nhập k) | Cách 1: từng voucher có số thứ tự, rồi dòng tổng số voucher và tổng giá trị. Cách 2: k voucher cuối, mới nhất in trước | Lô rỗng: "Lô voucher đang trống.". k sai: "Lỗi: Số voucher phải là số nguyên dương". Menu phụ sai: "Lựa chọn không hợp lệ." |
| 2. Phát thêm | Mã voucher và giá trị | "Đã phát ... trị giá ...k. Lô có n voucher." Mã trùng vẫn được phát | Mã không đủ 8 ký tự chữ hoặc số hoặc không bắt đầu bằng LZ. Giá trị không phải 10, 20, 50, 100 (kể cả 50.0 hay chữ). Lỗi thì lô không đổi |
| 3. Kiểm tra trùng | Chọn giải pháp 1 hoặc 2 | "Mã trùng: LZ3M9P0B (2 lần), LZ8K2Q1A (3 lần)". Mỗi mã chỉ in một lần, xếp tăng dần | Không có mã trùng thì in "Không có mã trùng." |
| 4. Đo so sánh | Không | Bảng n, thời gian giải pháp 1, giải pháp 2 | Không có |
| 5. Thoát | Không | "Đã khóa lô voucher. Tạm biệt!" | Lựa chọn khác 1 đến 5 thì báo không hợp lệ rồi hỏi lại |

## 2. Luồng chạy

Vòng lặp while vô hạn cho đến khi người dụng chọn thoát (option 5) ô mẫu có 7 voucher, trong đó LZ8K2Q1A xuất hiện 3 lần và LZ3M9P0B xuất hiện 2 lần nên đáp án đúng là [(LZ3M9P0B, 2), (LZ8K2Q1A, 3)], hai giải pháp chỉ đọc lô, không sửa và không đổi thứ tự lô

## 3. Hai giải pháp

### Giải pháp 1: đếm bằng cách duyệt lại cả lô

Với mỗi voucher, duyệt toàn bộ lô để đếm mã đó xuất hiện mấy lần. Nếu từ 2 lần trở lên và mã chưa được ghi vào kết quả thì ghi vào. Cuối cùng sort kết quả
Mỗi voucher tốn n bước đếm, có n voucher nên tổng cộng cỡ n*n bước

### Giải pháp 2: dùng dict để đếm

Duyệt lô một lần, mỗi voucher cộng 1 vào ô của mã đó trong dict. Sau đó lấy các mã có số đếm từ 2 trở lên rồi sort.

## 4. So sánh

n là số voucher, d là số mã khác nhau, k là số mã bị trùng.

| | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(n^2) | O(n + k log k): duyệt n lần, mỗi lần tra dict trung bình O(1), cuối cùng sort k mã |
| Bộ nhớ thêm | O(k), chỉ list kết quả | O(d), dict giữ mọi mã khác nhau, xấu nhất là O(n) |
| Dễ đọc | Dễ hiểu ý tưởng nhưng dài, có hai vòng lồng và một biến cờ | Ngắn hơn, gần với cách nghĩ "đếm số lần của từng mã" |
| Dễ sửa | Nhiều biến phụ nên dễ sai khi sửa | Ít chỗ sai |
| Lô 200.000 mã | Không dùng được: từ số đo ở n = 4.000 suy ra cỡ 16 đến 27 phút | Dùng tốt: đo được khoảng 48 ms |

Máy đo: Python 3.14.5, container Linux 2 vCPU. Mỗi ô lấy nhỏ nhất trong 3 lần chạy benchmark với number = 1.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 51,7 | 0,18 |
| 2.000 | 221,4 (x4,3) | 0,27 (x1,5) |
| 4.000 | 651,6 (x2,9) | 0,50 (x1,9) |

Nhận xét:
- Giải pháp 1 tăng cỡ x4 khi n gấp đôi (ở lần đo n = 2.000), đúng với O(n^2)
- Giải pháp 2 tăng khoảng x1,5 đến x1,9, gần với tuyến tính

=> Giải pháp 2 vì nó vừa có Big-O thấp hơn từ O(n^2) xuống O(n) với cả chỉ cần thêm một dict, đồng thời 1 cung chỉ cho ra kết quả chính xác khi số lượng nhỏ lớn hơn thì lag lổ máy, kể cả máy khỏe thì cx gây lag hoặc load chậm hơn do cần xử lý nhiều phép tính hơn 

