# Sudoku 9x9

Ứng dụng trò chơi Sudoku 9x9 giao diện tối (Dark Mode) viết bằng Python và `tkinter`.

## Tính năng chính
- **3 mức độ chơi:** Dễ (51 ô gợi ý), Vừa (41 ô gợi ý), Khó (31 ô gợi ý).
- **Hỗ trợ trực quan:** Làm nổi bật ô đang chọn, các ô cùng hàng/cột/khối 3x3, các ô cùng số và cảnh báo đỏ khi điền trùng.
- **Điều khiển:** Chọn ô bằng chuột hoặc 4 phím mũi tên; nhập số `1`–`9`; xóa bằng nút `Xóa`, `Backspace`, `Delete` hoặc `0`.
- **Tiện ích:** Đồng hồ đếm giờ, **Ván mới**, **Làm lại** và **Tự giải** (thuật toán Backtracking).

## Cách chạy

### Chạy trực tiếp trên Windows
Tải file `Sudoku.exe` trong repo (hoặc tại mục [Releases](https://github.com/masasan1802/Sudoku-9x9/releases)) và mở trực tiếp. Nếu Windows hiện bảng xanh cảnh báo SmartScreen, bấm **More info** → **Run anyway**.

### Chạy từ mã nguồn Python
Chỉ dùng thư viện chuẩn (`random`, `tkinter`), không cần cài thêm thư viện ngoài:

```bash
python sudoku.py
```

*(Trên Linux, nếu báo thiếu thư viện Tk, hãy cài gói `tk` / `python3-tk` tương ứng.)*

## Các file chính
- `sudoku.py`: Mã nguồn chính của trò chơi.
- `Sudoku.exe`: Bản đóng gói chạy trên Windows.
- `video_demo.mp4`: Video demo ứng dụng.
