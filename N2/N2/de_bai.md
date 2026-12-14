## N2. Tin rao bán xe đạp ở góc đồ cũ

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: ảnh, hai kiểu liên kết, phân biệt các thẻ nhấn mạnh, trích dẫn (Lesson 03)

**Bối cảnh.** Góc đồ cũ sinh viên đăng mỗi tin rao thành một trang. Tin bán xe đạp tuần trước của bạn Khang bị hỏi lại liên tục: người mua không tìm ra mã tin, có người mang thẻ ngân hàng vì không thấy dòng chỉ nhận tiền mặt, bấm xem bản đồ xong thì mất trang tin.

**Giao diện mẫu.** Trang bạn nộp, mở ở chế độ thiết bị 390 px, phải trông như ảnh dưới đây (kể cả tên trên tab). Dải đỏ và số bên phải chỉ để chú thích, không thuộc trang. Trang không dùng CSS.

![Giao diện mẫu N2 ở 390 px, có đánh số vùng](mau/mau_390.png)

| Vùng | Trên trang |
|---|---|
| 1 | Tên tin, tiêu đề lớn nhất |
| 2 | Ảnh xe ngay dưới tên tin, 320 x 240 px |
| 3 | Chỉ mã tin in đậm |
| 4 | Đoạn mô tả xe |
| 5 | Đoạn giá; cụm chỉ nhận tiền mặt in đậm |
| 6 | Một đoạn dẫn, bên dưới là lời nhận xét được trích dẫn (thụt vào) |
| 7 | Đoạn điểm hẹn, liên kết nằm cuối đoạn |
| 8 | Liên kết nằm riêng một đoạn |

Cùng trang đó ở màn hình máy tính 1280 px:

![Giao diện mẫu N2 ở 1280 px](mau/mau_1280.png)


**Yêu cầu.** Đánh dấu tin rao, không đổi câu chữ:

- "Bán xe đạp cũ" là tên tin. Ảnh xe đặt ngay dưới, rộng 320 px, không méo, có mô tả.
- Chỉ mã `XD-07` cần dễ thấy (không đánh dấu cả chữ "Mã tin"), nhưng không quan trọng hơn chữ xung quanh.
- "Chỉ nhận tiền mặt" là điều không được bỏ qua.
- Câu nhận xét là lời người khác, chép nguyên văn.
- "Xem bản đồ điểm hẹn" tới `https://example.com/ban-do/ky-tuc-xa-khu-b`, mở tab mới.
- "Xem các tin khác của góc đồ cũ" tới `https://example.com/goc-do-cu`, mở ngay trong tab hiện tại.

Tệp phát: `N2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/images/xe-dap.png` (ảnh gốc 400 x 300 px).

**Đầu ra.** Tệp `index.html`. Ví dụ quan sát ở 390 px:

| Quan sát | Giá trị |
|---|---|
| Kích thước ảnh trên trang | 320 x 240 px |
| `XD-07` và "Chỉ nhận tiền mặt" | cùng đậm, khác thẻ |
| Bấm hai liên kết | một mở tab mới, một thay trang hiện tại |

**Tự kiểm.** Trong thư mục `N2`, chạy `python kiem_tra.py`.
