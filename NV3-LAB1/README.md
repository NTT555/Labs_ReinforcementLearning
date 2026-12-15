# Lab 1 – Bài 4 – Value Iteration cho CartPole-v1

Mở [lab01.ipynb](lab01.ipynb) để xem phần của TV3. Notebook đã lưu kết quả và biểu đồ. Mọi hàm cần thiết đều nằm trong notebook.

## Kết quả lần chạy đã lưu

| Chỉ số | Kết quả |
|---|---:|
| Số bước chuyển dùng dựng mô hình | 100.000 |
| Số lượt quét tới khi Δ nhỏ hơn 10⁻⁶ | 1.376 |
| Tổng thưởng trung bình trên 100 episode | 164,50 |
| Độ lệch chuẩn tính trên 100 episode | 58,62 |
| Tổng thưởng nhỏ nhất và lớn nhất | 88 và 500 |

Sau mỗi lần chạy hoàn tất, notebook tự ghi thời gian thực thi vào [vi_summary.json](outputs/vi_summary.json). Trường `model_seconds` cho biết số giây lấy mẫu và dựng mô hình. Trường `vi_seconds` cho biết số giây chạy Value Iteration và trích xuất chính sách.

![Mức thay đổi của bảng giá trị qua các lượt quét và tổng thưởng theo episode](outputs/vi_evaluation.png)

## Dữ liệu cho nhóm

- [Chính sách](outputs/vi_policy.csv) có một dòng cho mỗi mã trạng thái. Hành động 0 là đẩy trái, 1 là đẩy phải. Hai cột cuối chứa số lần quan sát từng hành động. Nếu cả hai bằng 0, hành động 0 là lựa chọn dự phòng. Có 665 bước như vậy trong 16.450 bước kiểm thử.
- [Tổng hợp](outputs/vi_summary.json) chứa các mốc chia bin, tham số, thời gian và số liệu đánh giá. [Lịch sử hội tụ](outputs/vi_convergence.csv) ghi Δ sau từng lượt quét. [Kết quả đánh giá](outputs/vi_rewards.csv) lưu từng seed và điểm số.
- Khi ghép vào notebook chung, sao chép các ô của TV3 theo thứ tự. Thư mục `outputs` tính từ thư mục chạy kernel. Khi chạy từ gốc dự án nhóm, đặt `vi_out = Path("labs/lab01/outputs")` và dùng `vi_out.mkdir(parents=True, exist_ok=True)`.

## Cách chạy lại

1. Mở thư mục này trong VS Code có tiện ích Jupyter hoặc trong JupyterLab. Chọn kernel `rl_labs`. Môi trường thử nghiệm dùng Python 3.11. Nếu chuyển máy, cài các gói bằng `python -m pip install -r requirements.txt` trong môi trường Python đã chọn.
2. Chọn **Restart Kernel → Run All**. Chương trình tự lấy mẫu và ghi lại các tệp `vi_*` trong `outputs`. Thời gian phụ thuộc máy. Khi đổi cấu hình, cập nhật nhận xét ở mục 8 và bảng trên theo kết quả mới.
3. Để so sánh với PI, dùng cùng lưới, quy tắc xử lý kết thúc, cách thu mẫu và seed. Lần chạy này dùng 10 bin mỗi chiều, chọn đều hai hành động bằng NumPy với seed 42, reset môi trường lần đầu với seed 42 và dùng các seed 10000–10099 khi kiểm thử. Hệ số chiết khấu là 0,99. Các thông số này là lựa chọn thí nghiệm của TV3, cần đối chiếu với cấu hình chung trước khi so sánh.
