# Thực hành Học tăng cường · Lab01–Lab04

## 1. Tổng quan

Workspace gồm bốn bài thực hành độc lập. Chọn lab trong bảng dưới để đọc đề, rồi mở notebook cùng tên trong thư mục của lab. Notebook chứa mã và thí nghiệm. Các câu trả lời theo đề nằm trong báo cáo cùng thư mục.

| Bài | Chủ đề trong đề | Báo cáo |
|---|---|---|
| [Lab01](labs/lab01/docs/Lab1.pdf) | Tương tác với môi trường, mô hình MDP và quy hoạch động | [report_lab01.md](labs/lab01/report_lab01.md) |
| [Lab02](labs/lab02/docs/Lab2.pdf) | Q-learning và SARSA trên FrozenLake | [report_lab02.md](labs/lab02/report_lab02.md) |
| [Lab03](labs/lab03/docs/Lab3.pdf) | TD(0), n-step Q-learning và xấp xỉ hàm Q | [report_lab03.md](labs/lab03/report_lab03.md) |
| [Lab04](labs/lab04/docs/Lab4.pdf) | Deep Q-Network (DQN), bộ nhớ phát lại và mạng mục tiêu | [report_lab04.md](labs/lab04/report_lab04.md) |

## 2. Bài toán

Bốn đề bài khảo sát cách tác tử dùng trải nghiệm để ước lượng giá trị và chọn hành động. Đề Lab01 yêu cầu lập kế hoạch trên mô hình ước lượng. Đề Lab02 yêu cầu so sánh Q-learning và SARSA trên FrozenLake. Đề Lab03 yêu cầu so sánh TD(0) với Monte Carlo, khảo sát n-step Q-learning và xấp xỉ hàm Q. Đề Lab04 yêu cầu khảo sát tác dụng của bộ nhớ phát lại và mạng mục tiêu đối với DQN. Mỗi bài có thể bắt đầu từ đề và notebook của chính mình.

## 3. Chức năng chính

- **Khởi tạo thí nghiệm.** Dùng tiện ích đặt seed chung, sau đó cấu hình môi trường và tham số theo đề của lab đã chọn.
- **Triển khai và giải thích thuật toán.** Trình bày mã và công thức trong notebook. Trong báo cáo, dẫn câu trả lời dựa trên thực nghiệm đến mục tương ứng trong notebook hoặc tệp kết quả.
- **Đánh giá.** Chọn phép đo phù hợp với bài toán, chẳng hạn tỷ lệ đến đích trên FrozenLake, sai số dự đoán giá trị hoặc phần thưởng theo episode. Lưu biểu đồ và bảng số liệu thu được vào thư mục của lab đang chạy.

## 4. Kiến trúc hệ thống

Mỗi notebook điều phối một thí nghiệm từ khởi tạo môi trường, thu thập chuyển trạng thái, lập kế hoạch hoặc học, đến đánh giá và lưu kết quả. Các hàm dùng chung gồm [đặt seed](src/utils.py) và [vẽ đường phần thưởng](src/plotting.py). Thuật toán, mô hình và cấu hình riêng nằm trong lab tương ứng. Mỗi lab dùng một phiên kernel riêng và có thể dùng chung môi trường Conda khi các phiên bản thư viện tương thích.

## 5. Cấu trúc thư mục

```text
rl-labs-workspace/
├── docs/
│   ├── Chapter1_RL.pdf
│   ├── Chapter2_RL.pdf
│   ├── Chapter3_RL.pdf
│   ├── Chapter4_RL.pdf
│   └── Chapter5_RL.pdf
├── labs/
│   ├── lab01/
│   │   ├── docs/
│   │   │   └── Lab1.pdf
│   │   ├── outputs/
│   │   │   ├── cartpole_bins.png
│   │   │   ├── cartpole_random_frame.png
│   │   │   ├── dp_comparison.csv
│   │   │   ├── dp_convergence.png
│   │   │   ├── lab01_comparison.csv
│   │   │   ├── lab01_comparison.png
│   │   │   ├── mountaincar_demo.png
│   │   │   ├── mountaincar_random_frame.png
│   │   │   ├── notebook_output.txt
│   │   │   ├── pi_final_frame.png
│   │   │   ├── policy_reward_curve.png
│   │   │   ├── random_agent_CartPole-v1.png
│   │   │   ├── random_agent_MountainCar-v0.png
│   │   │   ├── state_bounds.csv
│   │   │   ├── transitions_preview.csv
│   │   │   └── vi_final_frame.png
│   │   ├── lab01.ipynb
│   │   ├── report_lab01.md
│   │   └── requirements.txt
│   ├── lab02/
│   │   ├── docs/
│   │   │   └── Lab2.pdf
│   │   ├── outputs/
│   │   ├── lab02.ipynb
│   │   └── report_lab02.md
│   ├── lab03/
│   │   ├── docs/
│   │   │   └── Lab3.pdf
│   │   ├── outputs/
│   │   ├── lab03.ipynb
│   │   └── report_lab03.md
│   └── lab04/
│       ├── docs/
│       │   └── Lab4.pdf
│       ├── outputs/
│       ├── lab04.ipynb
│       └── report_lab04.md
├── src/
│   ├── __init__.py
│   ├── plotting.py
│   └── utils.py
├── AGENTS.md
├── AI_USAGE.md
├── CLAUDE.md
├── README.md
├── requirements.txt
├── .cursor/
│   └── rules/
│       └── project.mdc
├── .github/
│   └── copilot-instructions.md
├── .windsurf/
│   └── rules/
│       └── project.md
├── .cursorrules
├── .gitignore
└── .windsurfrules
```

| Vị trí | Công dụng |
|---|---|
| [docs/](docs/) và [src/](src/) | Giáo trình, slide và tiện ích chung cho cả bốn lab. |
| `labs/labXX/docs/` | Đề và tài liệu của lab được chọn, với `XX` từ `01` đến `04`. |
| `labs/labXX/labXX.ipynb` | Mã, giải thích cách thực hiện và output của từng bước. |
| `labs/labXX/report_labXX.md` | Báo cáo trả lời câu hỏi của đề, đặt cùng cấp với notebook. |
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

Để kiểm thử, dùng **Restart Kernel → Run All** trong notebook đã chọn. Đối chiếu các cell đã thực thi, số liệu, biểu đồ và câu trả lời trong báo cáo với đề của chính lab đó. Với notebook còn ở dạng khung, chạy thành công cell thiết lập chỉ xác nhận phần thiết lập. Khi cần tái lập kết quả đã lưu, so sánh với bản trong Git vì notebook có thể ghi lại `outputs/`.

## 7. Ví dụ đầu vào và đầu ra

Trong Lab01, hàm rời rạc hóa CartPole chia mỗi chiều thành 10 bin. Với quan sát `(0.0273956, -0.00611216, 0.03585979, 0.0197368)`, hàm trả về chỉ số bin `(5, 4, 5, 5)` và mã trạng thái `5455`. [Output rời rạc hóa, Cell 76](labs/lab01/outputs/notebook_output.txt)

## 8. Kết quả

### Lab01

Bộ kết quả được lưu tại commit `f4a4c90`. Ở thí nghiệm Random Agent, mỗi môi trường chạy 120 episode với seed 42. Reward trung bình trên CartPole là **22,6833** (độ lệch chuẩn **11,7438**). Cả 120 episode MountainCar đều đạt **−200**. [Thống kê Random Agent](labs/lab01/outputs/notebook_output.txt)

Mô hình CartPole dùng 10 mẫu cho mỗi cặp trạng thái–hành động, tổng cộng 200.000 transitions. Trên 600.000 transitions kiểm chứng độc lập, khoảng cách biến phân toàn phần (TVD) trung bình giữa hai phân phối chuyển thực nghiệm là **0,3385**. [Output ước lượng và kiểm chứng](labs/lab01/outputs/notebook_output.txt)

Bảng dưới đánh giá ba policy trên cùng **100 seed khởi tạo CartPole** (2026–2125). Một episode thành công khi giữ thăng bằng đến giới hạn 500 bước. [Bảng đánh giá](labs/lab01/outputs/lab01_comparison.csv) · [Đường reward](labs/lab01/outputs/policy_reward_curve.png)

| Policy | Reward trung bình | Độ lệch chuẩn | Tỷ lệ thành công |
|---|---:|---:|---:|
| Random | 23,33 | 11,31 | 0% |
| Value Iteration (VI) | 284,24 | 93,63 | 8% |
| Policy Iteration (PI) | 284,24 | 93,63 | 8% |

Trên cùng mô hình, VI hoàn tất **930 vòng** trong **0,3916 s**, còn PI hoàn tất **7 vòng** trong **1,9176 s**. Mỗi vòng PI có bước giải hệ để đánh giá policy. Trong phép đo riêng bằng `tracemalloc`, bộ nhớ cấp phát đỉnh ghi nhận được là **0,7054 MiB** cho VI và **2,7180 MiB** cho PI. [Bảng đo DP](labs/lab01/outputs/dp_comparison.csv) · [Báo cáo Lab01](labs/lab01/report_lab01.md)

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
