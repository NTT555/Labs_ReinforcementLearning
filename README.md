# Thực hành Học tăng cường · Lab01–Lab04

## 1. Tổng quan

Workspace gồm bốn bài thực hành độc lập. Chọn đề, notebook hoặc báo cáo của từng lab trong bảng dưới. Notebook chứa mã và thí nghiệm. Các câu trả lời theo đề nằm trong báo cáo cùng thư mục.

| Bài | Chủ đề | Notebook | Báo cáo |
|---|---|---|---|
| [Lab01](labs/lab01/docs/Lab1.pdf) | Tương tác với môi trường, mô hình MDP và quy hoạch động | [lab01.ipynb](labs/lab01/lab01.ipynb) | [report_lab01.md](labs/lab01/report_lab01.md) |
| [Lab02](labs/lab02/docs/Lab2.pdf) | Q-learning và SARSA trên FrozenLake | [lab02.ipynb](labs/lab02/lab02.ipynb) | [report_lab02.md](labs/lab02/report_lab02.md) |
| [Lab03](labs/lab03/docs/Lab3.pdf) | TD(0), n-step Q-learning và xấp xỉ hàm Q | [lab03.ipynb](labs/lab03/lab03.ipynb) | [report_lab03.md](labs/lab03/report_lab03.md) |
| [Lab04](labs/lab04/docs/Lab4.pdf) | Deep Q-Network (DQN), bộ nhớ phát lại và mạng mục tiêu | [lab04.ipynb](labs/lab04/lab04.ipynb) | [report_lab04.md](labs/lab04/report_lab04.md) |

## 2. Bài toán

Bốn đề bài khảo sát cách tác tử dùng trải nghiệm để ước lượng giá trị và chọn hành động. Đề Lab01 yêu cầu lập kế hoạch trên mô hình ước lượng. Đề Lab02 yêu cầu so sánh Q-learning và SARSA trên FrozenLake. Đề Lab03 yêu cầu so sánh TD(0) với Monte Carlo, khảo sát n-step Q-learning và xấp xỉ hàm Q. Đề Lab04 yêu cầu khảo sát tác dụng của bộ nhớ phát lại và mạng mục tiêu đối với DQN. Mỗi bài có thể bắt đầu từ đề và notebook của chính mình.

## 3. Chức năng chính

- **Khởi tạo thí nghiệm.** Dùng tiện ích đặt seed chung, sau đó cấu hình môi trường và tham số theo đề của lab đã chọn.
- **Triển khai và giải thích thuật toán.** Trình bày mã và công thức trong notebook. Trong báo cáo, dẫn câu trả lời dựa trên thực nghiệm đến mục tương ứng trong notebook hoặc tệp kết quả.
- **Đánh giá.** Chọn phép đo phù hợp với bài toán, chẳng hạn tỷ lệ đến đích trên FrozenLake, sai số dự đoán giá trị hoặc phần thưởng theo episode. Lưu biểu đồ và bảng số liệu thu được vào thư mục của lab đang chạy.

## 4. Kiến trúc hệ thống

Mỗi notebook điều phối một thí nghiệm từ khởi tạo môi trường, thu thập chuyển trạng thái, lập kế hoạch hoặc học, đến đánh giá và lưu kết quả. Các hàm dùng chung gồm [đặt seed và tạo thư mục kết quả](src/utils.py) và [vẽ đường phần thưởng](src/plotting.py). Thuật toán, mô hình và cấu hình riêng nằm trong lab tương ứng. Mỗi lab dùng một phiên kernel riêng và có thể dùng chung môi trường Conda khi các phiên bản thư viện tương thích.

## 5. Cấu trúc thư mục

```text
rl-labs-workspace/
├── docs/                       # Giáo trình chung
├── src/
│   ├── __init__.py
│   ├── utils.py                # Seed và đường dẫn kết quả
│   └── plotting.py             # Reward và trung bình trượt
├── tests/
│   └── test_shared.py
├── labs/
│   └── labXX/                  # lab01, lab02, lab03 hoặc lab04
│       ├── docs/               # Đề bài
│       ├── labXX.ipynb
│       ├── report_labXX.md
│       ├── requirements.txt    # Khi có phụ thuộc riêng
│       └── outputs/
│           ├── figures/        # Hình của lần chạy hiện tại
│           ├── tables/         # Bảng của lần chạy hiện tại
│           └── reference/      # Bộ kết quả đã công bố của Lab01
├── AGENTS.md
├── AI_USAGE.md
├── README.md
└── requirements.txt
```

Mỗi notebook có năm phần theo thứ tự **thiết lập và đặt seed → môi trường → thuật toán → thực nghiệm → đánh giá và trực quan hóa**. Dùng tiêu đề cấp 3 cho từng bài hoặc thí nghiệm. Tách cell định nghĩa hàm khỏi cell chạy và đặt công thức cạnh phép tính tương ứng. Báo cáo giữ thứ tự câu hỏi của đề và dẫn đến bằng chứng.

Cell đầu gọi `set_seed()` và `prepare_output_dirs(lab_dir)`. Lưu hình qua `FIGURES_DIR` và bảng qua `TABLES_DIR`. Trong Lab01, chạy lại sẽ thay thế các tệp cùng tên ở hai thư mục này. Git bỏ qua các PNG và CSV sinh lại của Lab01. [Bộ kết quả tham chiếu](labs/lab01/outputs/reference/) được Git lưu riêng và không bị notebook ghi đè.

Khi mở workspace từ gốc, Cursor và Windsurf dùng trực tiếp [AGENTS.md](AGENTS.md). Các tệp hướng dẫn của [Claude Code](CLAUDE.md) và [GitHub Copilot](.github/copilot-instructions.md) cũng trỏ về quy tắc chung này. Khi chỉ mở một thư mục lab, có thể đọc quy tắc qua `../../AGENTS.md`.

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

Tại thư mục gốc, chạy `python -m unittest discover -s tests -v` để kiểm tra các tiện ích dùng chung. Sau đó dùng **Restart Kernel → Run All** trong notebook đã chọn. Đối chiếu các cell đã thực thi, bảng, biểu đồ và báo cáo với đề.

- **Lab01** tự lưu hình và bảng. Để xem mô phỏng từng bước ở mục 5.5, đặt `DELAY = 0.02` trong phần 1. Giá trị mặc định `0` chỉ hiển thị khung cuối. So sánh reward, TVD, số vòng lặp và tỷ lệ thành công với mục 8. Thời gian và bộ nhớ phụ thuộc lần đo.
- **Lab02–04** hiện có mã đặt seed và kiểm tra môi trường. Các phần 3–5 là khung triển khai theo đề. Chạy hết khung chỉ kiểm chứng hai phần đầu.

## 7. Ví dụ đầu vào và đầu ra

Trong Lab01, hàm rời rạc hóa CartPole chia mỗi chiều thành 10 bin. Với quan sát `(0.0273956, -0.00611216, 0.03585979, 0.0197368)`, hàm trả về chỉ số bin `(5, 4, 5, 5)` và mã trạng thái `5455`. [Output gốc, Cell 76 · nay là mục 4.2](labs/lab01/outputs/reference/notebook_output.txt)

Sau khi chạy [Lab01](labs/lab01/lab01.ipynb), mở `labs/lab01/outputs/tables/` để đối chiếu với [báo cáo](labs/lab01/report_lab01.md).

| Mục | Tệp được tạo | Nội dung kiểm tra |
|---|---|---|
| 4.2 | `state_index.csv` | Ánh xạ 10.000 mã thông thường sang bốn chỉ số bin |
| 4.3 | `tvd_comparison.csv` | Hai ngân sách 10 và 30 mẫu mỗi cặp, cùng tập kiểm chứng 30 mẫu mỗi cặp |
| 5.2 | `dp_comparison.csv` | Số vòng, thời gian, bộ nhớ và sai số Bellman trên nghiệm cuối |
| 5.3 | `policy_differences.csv`, `evaluation_returns.csv` | Action khác nhau theo mã trạng thái và tổng reward theo seed |

## 8. Kết quả

### Lab01

Số liệu dưới đây lấy từ lần chạy toàn bộ Lab01 tại commit `10b8da4`. Số cell trong nhật ký gốc theo phiên bản đó. Ở thí nghiệm Random Agent, mỗi môi trường chạy 120 episode với seed 42. Reward trung bình trên CartPole là **22,6833** (độ lệch chuẩn **11,7438**). Cả 120 episode MountainCar đều đạt **−200**. [Thống kê Random Agent](labs/lab01/outputs/reference/notebook_output.txt)

Mô hình CartPole dùng 30 mẫu cho mỗi cặp trạng thái–hành động, tổng cộng 600.000 transitions. Tập xây dựng dùng seed 42 và tập kiểm chứng dùng seed 43. Trên 600.000 transitions kiểm chứng độc lập, khoảng cách biến phân toàn phần (TVD) trung bình giữa hai phân phối chuyển thực nghiệm là **0,2427**. [Output ước lượng và kiểm chứng](labs/lab01/outputs/reference/notebook_output.txt)

Bảng dưới đánh giá ba policy trên cùng **100 seed khởi tạo CartPole** (2026–2125). Một episode thành công khi giữ thăng bằng đến giới hạn 500 bước. [Bảng đánh giá](labs/lab01/outputs/reference/tables/lab01_comparison.csv) · [Đường reward](labs/lab01/outputs/reference/figures/policy_reward_curve.png)

| Policy | Reward trung bình | Độ lệch chuẩn | Tỷ lệ thành công |
|---|---:|---:|---:|
| Random | 23,33 | 11,31 | 0% |
| Value Iteration (VI) | 344,32 | 93,30 | 14% |
| Policy Iteration (PI) | 344,32 | 93,30 | 14% |

Trên cùng mô hình, VI hoàn tất **840 vòng** trong **0,3881 s**, còn PI hoàn tất **7 vòng** trong **5,2211 s**. Mỗi vòng PI có bước giải hệ để đánh giá policy. Trong phép đo riêng bằng `tracemalloc`, bộ nhớ cấp phát đỉnh ghi nhận được là **0,7023 MiB** cho VI và **3,5352 MiB** cho PI. [Bảng đo DP](labs/lab01/outputs/reference/tables/dp_comparison.csv) · [Báo cáo Lab01](labs/lab01/report_lab01.md)

### Lab02–Lab04

| Bài | Trạng thái |
|---|---|
| Lab02 | chưa có kết quả thực nghiệm |
| Lab03 | chưa có kết quả thực nghiệm |
| Lab04 | chưa có kết quả thực nghiệm |

## 9. Hạn chế

Mỗi lab đo một mục tiêu khác nhau. Tỷ lệ đến đích trong FrozenLake, sai số dự đoán giá trị và số bước giữ thăng bằng trong CartPole phải được diễn giải theo môi trường và cấu hình tương ứng. Lab01 dùng một seed để thu mẫu xây dựng mô hình. VI và PI có cùng reward trung bình trên tập đánh giá này. Mức biến động khi thu mẫu lại mô hình bằng seed khác vẫn cần được đo.

## 10. Hướng cải tiến

Với Lab01, có thể lặp lại bước thu mẫu với nhiều seed để đo mức biến động reward giữa các mô hình. Khi một lab có kết quả mới, cập nhật mục 8 kèm liên kết đến notebook đã chạy hoặc tệp số liệu đã kiểm chứng.
