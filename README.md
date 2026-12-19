# Thực hành Học tăng cường

## 1. Tổng quan

Workspace dành cho sinh viên thực hiện và giảng viên rà soát các bài thực hành Học tăng cường (Reinforcement Learning). Mỗi lab có đề riêng và dùng notebook Jupyter làm nơi trình bày thuật toán, thí nghiệm và nhận xét. Phần hướng dẫn chạy, ví dụ và số liệu dưới đây lấy từ [bản Lab01 đã kiểm chứng](https://github.com/NTT555/Labs_ReinforcementLearning/tree/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/labs/lab01).

## 2. Bài toán

Mỗi lab trả lời câu hỏi trong đề bằng một thí nghiệm có thể chạy lại. Chẳng hạn, Lab01 đặt câu hỏi: sau khi rời rạc hóa trạng thái CartPole và ước lượng mô hình từ các bước tương tác, chính sách do quy hoạch động tìm được giữ thăng bằng bao lâu so với chính sách chọn hành động ngẫu nhiên? Nhóm đo tổng phần thưởng mỗi episode trên cùng tập trạng thái khởi đầu để so sánh ba chính sách.

## 3. Chức năng chính

- Khảo sát trạng thái, hành động, phần thưởng và điều kiện kết thúc của CartPole và MountainCar trong Gymnasium.
- Chạy tác tử ngẫu nhiên (Random Agent) trên cả hai môi trường và vẽ đường phần thưởng theo episode.
- Với CartPole, mã hóa trạng thái thành các ô rời rạc, thu mẫu để ước lượng xác suất chuyển và phần thưởng, rồi tìm chính sách bằng Value Iteration (VI) và Policy Iteration (PI).
- So sánh phần thưởng, độ ổn định, số lượt quét và tài nguyên tính toán. Lưu bảng số liệu và hình để người đọc kiểm tra các nhận xét trong notebook.

Các chức năng trên thuộc Lab01. Phạm vi từng lab khác được xác định trong đề tương ứng.

## 4. Kiến trúc hệ thống

Notebook điều phối thí nghiệm và chứa các hàm riêng của lab. Cell đầu dùng `set_seed()` từ `src/utils.py`; các cell vẽ đường phần thưởng dùng `plot_rewards()` từ `src/plotting.py`. Mỗi lab chạy trong một phiên kernel độc lập, có thể dùng chung môi trường Conda khi phiên bản thư viện tương thích.

Trong Lab01, Gymnasium sinh các bước tương tác → bộ mã hóa chuyển quan sát thành mã trạng thái → bộ ước lượng tạo mô hình MDP → VI và PI tính chính sách → notebook đánh giá chính sách trong môi trường và ghi kết quả vào `outputs/`. Random Agent cung cấp mốc so sánh.

## 5. Cấu trúc thư mục

| Vị trí | Nội dung |
|---|---|
| [docs/](docs/) | Giáo trình và slide dùng chung. |
| [src/](src/) | Tiện ích đặt seed và vẽ biểu đồ. |
| [labs/](labs/) | Các bài tập độc lập. Trong mỗi thư mục lab, `docs/` chứa đề, `labXX.ipynb` chứa bài làm và `outputs/` chứa kết quả. |
| `requirements.txt` và `labs/labXX/requirements.txt` | Phụ thuộc chung và phụ thuộc bổ sung của từng lab, nếu có. |
| [AGENTS.md](AGENTS.md) | Quy tắc chung. Codex đọc trực tiếp; Claude Code, Cursor, Windsurf và GitHub Copilot có tệp hướng dẫn trỏ về đây. |
| [AI_USAGE.md](AI_USAGE.md) | Nhật ký sử dụng AI, đóng góp của thành viên và bằng chứng kiểm chứng theo lab. |

Khi cần kiểm tra IDE đang nạp quy tắc từ đâu, xem [CLAUDE.md](CLAUDE.md), [quy tắc Cursor](.cursor/rules/project.mdc), [quy tắc Windsurf](.windsurf/rules/project.md) hoặc [hướng dẫn GitHub Copilot](.github/copilot-instructions.md). Hai tệp `.cursorrules` và `.windsurfrules` hỗ trợ phiên bản cũ.

## 6. Cài đặt, chạy và kiểm thử

**Cài đặt.** Để làm theo ví dụ, mở thư mục gốc của bản có `labs/lab01/lab01.ipynb` và `labs/lab01/requirements.txt` (xem liên kết ở mục 1). Chạy trong terminal có Conda:

```bash
conda create -n rl_labs python=3.10 -y
conda activate rl_labs
python -m pip install -r requirements.txt
python -m pip install -r labs/lab01/requirements.txt
python -m ipykernel install --user --name rl_labs --display-name "Python (rl_labs)"
```

Lab01 dùng thêm `pandas` để xử lý bảng và `pygame-ce` để kết xuất hình. Khi làm lab khác, dùng danh sách phụ thuộc của chính lab đó. Tạo môi trường Conda riêng nếu các phiên bản xung đột.

**Chạy.** Từ thư mục gốc, mở Jupyter bằng các lệnh sau, chọn `lab01.ipynb` và kernel **Python (rl_labs)**.

```bash
cd labs/lab01
jupyter notebook
```

Trong VS Code, mở thư mục gốc bằng **File → Open Folder**, mở notebook rồi chọn kernel ở **Select Kernel**. Thư mục làm việc cho thí nghiệm là `labs/lab01/`. Cell đầu của Lab01 nhận diện gốc dự án và chuyển về thư mục lab để các đường dẫn `outputs/` nhất quán. Khi giao việc cho AI, nêu tên lab. Nếu chỉ mở thư mục lab, yêu cầu công cụ đọc `../../AGENTS.md`.

**Kiểm thử.** Chọn **Restart Kernel → Run All**. Với phiên bản ở mục 1, kiểm tra cả 31 cell code chạy hết, các assertion về xác suất chuyển, policy và sai số Bellman đều đạt, hai cell render hiển thị ảnh. Mở `outputs/lab01_comparison.csv` và đối chiếu với mục 8. Lần chạy sẽ ghi lại kết quả trong `outputs/`; để so với mốc cũ, dùng một bản sao của lab hoặc đối chiếu với bản đã lưu trong Git.

## 7. Ví dụ đầu vào và đầu ra

Trong mục 4.1 của notebook Lab01, nhập quan sát CartPole `(-0.3, 0.2, 0.05, -0.4)` theo thứ tự vị trí xe, vận tốc xe, góc thanh và vận tốc góc. Hàm `mdp_encode` trả về chỉ số bin trên từng chiều và mã dùng để tra bảng trạng thái.

| Lời gọi | Chỉ số bin | Mã trạng thái |
|---|---|---:|
| `mdp_encode((-0.3, 0.2, 0.05, -0.4), 4)` | `(1, 2, 2, 1)` | 105 |
| `mdp_encode((-0.3, 0.2, 0.05, -0.4), 8)` | `(3, 4, 4, 3)` | 1827 |

## 8. Kết quả

Lab01 dùng lưới 8 bin mỗi chiều và 100.000 bước thu mẫu với seed 42 để lập mô hình CartPole. Khi đánh giá trên cùng 500 seed khởi tạo (10.000–10.499), mỗi bước giữ được thanh mang lại một điểm. Độ lệch chuẩn trong bảng đo biến động giữa các episode.

| Chính sách | Reward trung bình | Độ lệch chuẩn | Lượt quét để hội tụ |
|---|---:|---:|---|
| Random | 21,848 | 11,07 | Không áp dụng |
| VI | 170,564 | 82,01 | 1.376 |
| PI | 169,144 | 81,86 | 7.700 lượt đánh giá trong 8 vòng cải thiện |

Cả hai chính sách DP giữ thăng bằng lâu hơn Random trong thí nghiệm này. Lần chạy lại ngày 20/12/2026 tái lập các giá trị reward và số lượt quét. [Bảng kết quả gốc](https://github.com/NTT555/Labs_ReinforcementLearning/blob/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/labs/lab01/outputs/lab01_comparison.csv) · [Nhật ký chạy lại](https://github.com/NTT555/Labs_ReinforcementLearning/blob/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/AI_USAGE.md#lab-01)

## 9. Hạn chế

Mô hình 8 bin chỉ quan sát được 524 trong 8.192 cặp trạng thái–hành động (6,40%). Kết quả đánh giá dựa trên một seed thu mẫu nên chưa đủ để xếp hạng VI và PI theo chênh lệch reward nhỏ giữa hai phương pháp. Thứ tự nhanh/chậm theo thời gian thực thi đã thay đổi giữa hai lần chạy trên cùng mô hình.

## 10. Hướng cải tiến

- Lặp lại bước thu mẫu với nhiều seed, giữ tập seed đánh giá ghép cặp và báo cáo mức biến động giữa các mô hình.
- So sánh chiến lược khám phá ở cùng ngân sách 100.000 bước để xem độ phủ và reward có cùng tăng hay không.
- Bổ sung phép thử cho quan sát đúng mốc chia bin, giá trị ngoài khoảng và trường hợp thuật toán hết số lượt quét trước khi hội tụ.
