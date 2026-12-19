# Thực hành Học tăng cường · Lab01–Lab04

## 1. Tổng quan

Workspace gồm bốn bài thực hành độc lập. Chọn lab trong bảng dưới để đọc đề, rồi mở notebook cùng tên trong thư mục của lab. Mỗi notebook là nơi triển khai thuật toán, chạy thí nghiệm và trả lời câu hỏi của bài đó.

| Bài | Chủ đề trong đề | Thư mục |
|---|---|---|
| [Lab01](labs/lab01/docs/Lab1.pdf) | Tương tác với môi trường, mô hình MDP và quy hoạch động | [labs/lab01/](labs/lab01/) |
| [Lab02](labs/lab02/docs/Lab2.pdf) | Q-learning và SARSA trên FrozenLake | [labs/lab02/](labs/lab02/) |
| [Lab03](labs/lab03/docs/Lab3.pdf) | TD(0), n-step Q-learning và xấp xỉ hàm Q | [labs/lab03/](labs/lab03/) |
| [Lab04](labs/lab04/docs/Lab4.pdf) | Deep Q-Network (DQN), bộ nhớ phát lại và mạng mục tiêu | [labs/lab04/](labs/lab04/) |

## 2. Bài toán

Bốn lab khảo sát cách tác tử dùng trải nghiệm để ước lượng giá trị và chọn hành động. Lab01 lập kế hoạch trên mô hình ước lượng. Lab02 học trực tiếp bảng giá trị hành động. Lab03 xem xét ảnh hưởng của số bước cập nhật và cách biểu diễn giá trị. Lab04 khảo sát các kỹ thuật ổn định huấn luyện mạng Q. Mỗi bài có thể bắt đầu từ đề và notebook của chính mình.

## 3. Chức năng chính

- **Khởi tạo thí nghiệm.** Các notebook dùng tiện ích đặt seed chung, sau đó cấu hình môi trường và tham số theo đề của từng lab.
- **Triển khai và giải thích thuật toán.** Mã, công thức, câu hỏi và nhận xét nằm cùng nhau trong notebook. Người đọc có thể đối chiếu mỗi kết quả với cell tạo ra nó.
- **Đánh giá.** Chọn phép đo phù hợp với bài toán, chẳng hạn tỷ lệ đến đích trên FrozenLake, sai số dự đoán giá trị hoặc phần thưởng theo episode. Notebook lưu biểu đồ và bảng kết quả vào thư mục của lab đang chạy.

## 4. Kiến trúc hệ thống

Mỗi notebook điều phối một thí nghiệm từ khởi tạo môi trường, thu thập chuyển trạng thái, lập kế hoạch hoặc học, đến đánh giá và lưu kết quả. Các hàm dùng chung gồm [đặt seed](src/utils.py) và [vẽ đường phần thưởng](src/plotting.py). Thuật toán, mô hình và cấu hình riêng nằm trong lab tương ứng. Mỗi lab dùng một phiên kernel riêng và có thể dùng chung môi trường Conda khi các phiên bản thư viện tương thích.

## 5. Cấu trúc thư mục

| Vị trí | Công dụng |
|---|---|
| [docs/](docs/) và [src/](src/) | Giáo trình, slide và tiện ích chung cho cả bốn lab. |
| `labs/labXX/docs/` | Đề và tài liệu của lab được chọn, với `XX` từ `01` đến `04`. |
| `labs/labXX/labXX.ipynb` | Điểm chạy và báo cáo của từng lab. |
| `labs/labXX/outputs/` | Kết quả, bảng số liệu và hình của lab. |
| [requirements.txt](requirements.txt) và `labs/labXX/requirements.txt` | Phụ thuộc chung và danh sách bổ sung của lab khi có. |
| [AGENTS.md](AGENTS.md) và [AI_USAGE.md](AI_USAGE.md) | Quy tắc làm việc chung và nhật ký đóng góp, kiểm chứng theo lab. |

Các tệp cho [Claude Code](CLAUDE.md), [Cursor](.cursor/rules/project.mdc), [Windsurf](.windsurf/rules/project.md) và [GitHub Copilot](.github/copilot-instructions.md) trỏ về quy tắc ở gốc. Khi chỉ mở một thư mục lab, có thể đọc quy tắc qua `../../AGENTS.md`.

## 6. Cài đặt, chạy và kiểm thử

Từ thư mục gốc, mở **PowerShell có Conda**. Tạo môi trường một lần và cài các gói dùng chung:

```powershell
conda create -n rl_labs python=3.10 -y
conda activate rl_labs
python -m pip install -r requirements.txt
python -m ipykernel install --user --name rl_labs --display-name "Python (rl_labs)"
```

Chọn một trong bốn lab. Lệnh sau cài phụ thuộc riêng nếu có và mở đúng notebook với thư mục làm việc là thư mục của lab:

```powershell
$lab = Read-Host "Chọn lab01, lab02, lab03 hoặc lab04"
Set-Location "labs/$lab"
if (Test-Path requirements.txt) { python -m pip install -r requirements.txt }
jupyter notebook "$lab.ipynb"
```

Chọn kernel **Python (rl_labs)**. Với các phần dùng mạng nơ-ron trong Lab03 và Lab04, kiểm tra PyTorch trong môi trường bằng `python -c "import torch; print(torch.__version__)"`. Nếu môi trường chưa có gói này, cài bằng `python -m pip install torch` cho môi trường dùng ở lab đó. Trong VS Code, mở workspace từ gốc, chọn notebook và kernel tương ứng, rồi kiểm tra thư mục làm việc của kernel bằng `Path.cwd()` sau khi import `Path` từ `pathlib`.

Để kiểm thử, dùng **Restart Kernel → Run All** trong notebook đã chọn. Đối chiếu các cell đã thực thi, số liệu, biểu đồ và phần trả lời với đề của chính lab đó. Với notebook còn ở dạng khung, chạy thành công cell thiết lập chỉ xác nhận phần thiết lập. Khi cần tái lập kết quả đã lưu, so sánh với bản trong Git vì notebook có thể ghi lại `outputs/`.

## 7. Ví dụ đầu vào và đầu ra

| Bài | Đầu vào minh họa | Đầu ra và cách đọc |
|---|---|---|
| Lab01 | Quan sát CartPole `(-0.3, 0.2, 0.05, -0.4)`, chia 4 bin mỗi chiều | Ví dụ đã chạy cho chỉ số bin `(1, 2, 2, 1)` và mã trạng thái `105`. |
| Lab02 | Một bước FrozenLake gồm ô hiện tại, hành động, reward và ô kế tiếp | Q-learning cập nhật một phần tử của bảng Q. Với SARSA, phép cập nhật dùng thêm hành động tiếp theo đã chọn. |
| Lab03 | Một bước chưa kết thúc với `V(s)=0`, `r=1`, `V(s′)=2`, `α=0,1`, `γ=0,9` | Tính tay theo TD(0) được `V(s)` mới bằng `0,28`. Có thể dùng giá trị này để kiểm tra hàm cập nhật. |
| Lab04 | Một quan sát CartPole gồm 4 giá trị đưa qua mạng Q | Theo thiết kế, mạng trả về 2 giá trị Q, một cho mỗi hành động. Có thể kiểm tra kích thước đầu ra trước khi huấn luyện. |

## 8. Kết quả

| Bài | Bằng chứng hiện có |
|---|---|
| Lab01 | Bản đã kiểm chứng đánh giá ba chính sách trên cùng 500 seed CartPole. Reward trung bình đạt **21,848** với Random, **170,564** với VI và **169,144** với PI. Có thể mở [notebook đã chạy](https://github.com/NTT555/Labs_ReinforcementLearning/blob/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/labs/lab01/lab01.ipynb) và [bảng kết quả](https://github.com/NTT555/Labs_ReinforcementLearning/blob/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/labs/lab01/outputs/lab01_comparison.csv) ở phiên bản này nếu nhánh đang mở chỉ có đề. |
| Lab02 | [Notebook](labs/lab02/lab02.ipynb) có khung thiết lập. Chưa có kết quả huấn luyện Q-learning và SARSA trong thư mục lab của bản đang mô tả. |
| Lab03 | [Notebook](labs/lab03/lab03.ipynb) có khung thiết lập. Chưa có đường sai số TD(0), kết quả n-step hoặc kết quả mạng Q trong thư mục lab của bản đang mô tả. |
| Lab04 | [Notebook](labs/lab04/lab04.ipynb) có khung thiết lập. Chưa có đường loss, reward hay kết quả so sánh các cấu hình DQN trong thư mục lab của bản đang mô tả. |

## 9. Hạn chế

Mỗi lab đo một mục tiêu khác nhau. Tỷ lệ đến đích trong FrozenLake, sai số dự đoán giá trị và số bước giữ thăng bằng trong CartPole phải được diễn giải theo môi trường và cấu hình tương ứng. Riêng kết quả Lab01 dùng một seed thu mẫu, nên chênh lệch reward giữa VI và PI chưa đủ để xếp hạng hai thuật toán trên các mô hình khác. Với Lab02–Lab04, hiện chỉ có thể đối chiếu thiết kế với đề cho đến khi có kết quả thực nghiệm.

## 10. Hướng cải tiến

| Bài | Bước tiếp theo có thể kiểm chứng |
|---|---|
| Lab01 | Lặp lại bước thu mẫu với nhiều seed và đo mức biến động reward giữa các mô hình. |
| Lab02 | Vẽ đường học Q-learning và SARSA trên cùng cấu hình FrozenLake trơn, so sánh khi thay đổi tốc độ giảm epsilon. |
| Lab03 | Kiểm tra hàm TD(0) bằng ví dụ tính tay, sau đó đối chiếu sai số với Monte Carlo và đường học với các giá trị `n = 1, 3, 5` theo đề. |
| Lab04 | Kiểm tra kích thước đầu ra của mạng Q, sau đó so sánh reward và loss khi lần lượt tắt bộ nhớ phát lại hoặc mạng mục tiêu. |
