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

Bốn đề bài khảo sát cách tác tử dùng trải nghiệm để ước lượng giá trị và chọn hành động. Đề Lab01 yêu cầu lập kế hoạch trên mô hình ước lượng. Đề Lab02 yêu cầu so sánh Q-learning và SARSA trên FrozenLake. Đề Lab03 yêu cầu so sánh TD(0) với Monte Carlo, khảo sát n-step Q-learning và xấp xỉ hàm Q. Đề Lab04 yêu cầu khảo sát tác dụng của bộ nhớ phát lại và mạng mục tiêu đối với DQN. Mỗi bài có thể bắt đầu từ đề và notebook của chính mình.

## 3. Chức năng chính

- **Khởi tạo thí nghiệm.** Dùng tiện ích đặt seed chung, sau đó cấu hình môi trường và tham số theo đề của lab đã chọn.
- **Triển khai và giải thích thuật toán.** Trình bày mã, công thức và nhận xét trong notebook. Khi có kết quả, dẫn tới cell tạo ra kết quả đó.
- **Đánh giá.** Chọn phép đo phù hợp với bài toán, chẳng hạn tỷ lệ đến đích trên FrozenLake, sai số dự đoán giá trị hoặc phần thưởng theo episode. Lưu biểu đồ và bảng số liệu thu được vào thư mục của lab đang chạy.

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

Trong Lab01, quan sát CartPole `(-0.3, 0.2, 0.05, -0.4)` với 4 bin mỗi chiều cho chỉ số bin `(1, 2, 2, 1)` và mã trạng thái `105`. Ví dụ này được lưu tại mục 4.1 trong [notebook đã chạy](https://github.com/NTT555/Labs_ReinforcementLearning/blob/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/labs/lab01/lab01.ipynb).

## 8. Kết quả

| Bài | Kết quả hoặc trạng thái |
|---|---|
| Lab01 | Bản đã kiểm chứng đánh giá ba chính sách trên cùng 500 seed CartPole. Reward trung bình đạt **21,848** với Random, **170,564** với VI và **169,144** với PI. Có thể mở [notebook đã chạy](https://github.com/NTT555/Labs_ReinforcementLearning/blob/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/labs/lab01/lab01.ipynb) và [bảng kết quả](https://github.com/NTT555/Labs_ReinforcementLearning/blob/307a52a2d5592a6e1513b9b4b01b3d15a74f194d/labs/lab01/outputs/lab01_comparison.csv) ở phiên bản này nếu nhánh đang mở chỉ có đề. |
| Lab02 | chưa có kết quả thực nghiệm |
| Lab03 | chưa có kết quả thực nghiệm |
| Lab04 | chưa có kết quả thực nghiệm |

## 9. Hạn chế

Mỗi lab đo một mục tiêu khác nhau. Tỷ lệ đến đích trong FrozenLake, sai số dự đoán giá trị và số bước giữ thăng bằng trong CartPole phải được diễn giải theo môi trường và cấu hình tương ứng. Riêng kết quả Lab01 dùng một seed thu mẫu, nên chênh lệch reward giữa VI và PI chưa đủ để xếp hạng hai thuật toán trên các mô hình khác.

## 10. Hướng cải tiến

Với Lab01, có thể lặp lại bước thu mẫu với nhiều seed để đo mức biến động reward giữa các mô hình. Khi một lab có kết quả mới, cập nhật mục 8 kèm liên kết đến notebook đã chạy hoặc tệp số liệu đã kiểm chứng.
