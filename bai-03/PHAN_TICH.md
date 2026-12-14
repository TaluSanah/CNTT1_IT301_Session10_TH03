# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output


| Chức năng       | Input        | Output                                      | Trường hợp lỗi                                                                                                          |
| ----------------- | ------------ | ------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------- |
| Xem mẫu          | Không có   | In danh sách mẫu, đánh số từ 1        | Không có                                                                                                                  |
| Thêm mẫu        | Chuỗi mẫu  | Thêm mẫu hợp lệ và in số thứ tự     | Rỗng/quá 200 ký tự: Lỗi: Mẫu in phải có từ 1 đến 200 ký tự. Sai cấu trúc: in lỗi đầu tiên kèm vị trí. |
| Kiểm tra kiểu 1 | Mẫu in      | Hợp lệ hoặc Không hợp lệ              | Chọn sai kiểu: Lựa chọn không hợp lệ.                                                                                |
| Kiểm tra kiểu 2 | Mẫu in      | Hợp lệ hoặc lỗi chi tiết kèm vị trí | Báo lỗi ngoặc/nháy đầu tiên.                                                                                         |
| Thoát            | Lựa chọn 4 | Đã lưu các mẫu in. Tạm biệt!         | Lựa chọn menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.                                         |

check_template trả None nếu hợp lệ, nếu không trả thông báo lỗi. is_balanced trả True/False. add_template làm sạch, kiểm tra rồi mới thêm. pop/peek khi LinkedStack rỗng báo IndexError("ngăn xếp rỗng").

## 2. Luồng chương trình

* Tạo danh sách mẫu, hiện menu và đọc lựa chọn.
* Xem thì in danh sách; thêm thì làm sạch và kiểm tra trước khi thêm.
* Kiểm tra thì hỏi kiểu: kiểu 1 in đúng/sai, kiểu 2 in chi tiết lỗi.
* Lỗi dữ liệu chỉ kết thúc lượt đó; menu tiếp tục. Chọn thoát để kết thúc chương trình.

## 3. Chạy tay check_template


| Mẫu        | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận                                                        |
| ----------- | ------------------ | ---------------------------- | ----------------------------------------------------------------- |
| Giảm (10%] | ( (6)              | [('(', 6)]                   | Tiếp tục.                                                       |
| Giảm (10%] | ] (10)             | [('(', 6)]                   | Dừng: Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6. |
| ([)]        | ( (1)              | [('(', 1)]                   | Tiếp tục.                                                       |
| ([)]        | [ (2)              | [('(', 1), ('[', 2)]         | Tiếp tục.                                                       |
| ([)]        | ) (3)              | [('(', 1), ('[', 2)]         | Dừng: Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2.  |

Khi báo lỗi, stack thể hiện trạng thái ngay trước ký tự sai.

## 4. Big-O, bộ nhớ

Với n ký tự, thời gian kiểm tra là O(n); mỗi ký tự được quét một lần, push/pop là O(1). Bộ nhớ phụ là O(k), tối đa O(n), khi có nhiều ngoặc mở liên tiếp hoặc lồng nhau. Đếm ngoặc không đủ: ([)] có số lượng ngoặc mở/đóng bằng nhau nhưng sai thứ tự; stack kiểm tra được loại và thứ tự cặp.
