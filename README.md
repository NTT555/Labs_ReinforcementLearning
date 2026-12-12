# Reinforcement Learning Labs Workspace

## 1. Project Overview
Workspace tổng hợp các bài lab môn Học tăng cường (Reinforcement Learning), được tổ chức theo cấu trúc module hóa với Jupyter Notebook.

## 2. Folder Structure
- `docs/`: Chứa tài liệu giáo trình, slide bài giảng chung cho cả môn học.
- `src/`: Chứa các hàm tiện ích dùng chung (`utils.py`, `plotting.py`).
- `labs/`: Chứa từng bài lab độc lập, mỗi lab gồm `docs/` (đề bài & tài liệu), `labXX.ipynb` (code & báo cáo) và `outputs/` (biểu đồ, kết quả).

## 3. Installation & Run
Chạy các lệnh cài đặt từ thư mục gốc của workspace:

```bash
conda create -n rl_labs python=3.10 -y
conda activate rl_labs
python -m pip install -r requirements.txt
python -m ipykernel install --user --name rl_labs --display-name "Python (rl_labs)"
```

Notebook hiện dùng `sys.path.append('../..')`, nên thư mục làm việc của kernel phải là thư mục chứa notebook, ví dụ `labs/lab01/`. Đường dẫn tương đối `outputs/` cũng được tính từ thư mục này.

- **Jupyter:** từ thư mục gốc workspace, chạy các lệnh dưới đây, mở `lab01.ipynb` và chọn kernel **Python (rl_labs)**:

  ```bash
  conda activate rl_labs
  cd labs/lab01
  jupyter notebook
  ```

- **VS Code:** dùng **File → Open Folder** mở thư mục gốc workspace để AI đọc được rules chung, mở notebook của lab và chọn **Select Kernel → Python Environments → rl_labs**. Thư mục làm việc của kernel vẫn phải là thư mục chứa notebook; có thể kiểm tra bằng `Path.cwd()` sau khi import `Path` từ `pathlib`. Nếu IDE khởi chạy kernel ở thư mục khác, dùng cách chạy Jupyter từ thư mục lab như trên.

Khi hoàn thành, dùng **Restart Kernel → Run All**, kiểm tra kết quả theo đề và các biểu đồ trong `outputs/`.

## 4. Làm việc độc lập theo lab và IDE

Mỗi lab là một bài riêng: chỉ đọc đề trong `labs/labXX/docs/`, triển khai và kiểm tra notebook của lab đang làm. Không cần hoàn thành hoặc chạy các lab trước đó. Các lab dùng chung tiện ích `src/`, nhưng không import code hoặc dùng kết quả từ lab khác. Mỗi lab dùng kernel riêng; có thể dùng chung Conda environment nếu các phiên bản thư viện tương thích.

Nếu lab cần thư viện bổ sung, ghi vào `labs/labXX/requirements.txt` khi phát sinh và cài vào environment dùng cho lab đó bằng `python -m pip install -r labs/labXX/requirements.txt` từ thư mục gốc. Dùng environment riêng nếu có xung đột phiên bản.

Mở thư mục gốc workspace trong IDE và ghi rõ lab khi giao việc, ví dụ: `Đọc AGENTS.md và labs/lab02/docs/, chỉ triển khai labs/lab02/lab02.ipynb và lưu kết quả trong labs/lab02/outputs/.`

Rules nằm ở một nguồn duy nhất là [AGENTS.md](AGENTS.md). Các file sau giúp công cụ đọc nguồn này:

| Công cụ | File hướng dẫn |
| --- | --- |
| Công cụ hỗ trợ AGENTS.md, ví dụ Codex | `AGENTS.md` |
| Claude Code | `CLAUDE.md` |
| Cursor | `.cursor/rules/project.mdc` (giữ `.cursorrules` cho bản cũ) |
| Windsurf | `.windsurf/rules/project.md` (giữ `.windsurfrules` cho bản cũ) |
| GitHub Copilot trong IDE | `.github/copilot-instructions.md` |

Nếu công cụ không tự đọc rules hoặc chỉ mở một thư mục lab, đính kèm/yêu cầu đọc `AGENTS.md` ở gốc workspace (`../../AGENTS.md` tính từ thư mục lab). Kiểm tra agent đã đọc rules và xác định đúng lab trước khi triển khai. Không cần cài skill Ponytail để sử dụng rules của project.

Tham khảo định dạng rules: [Cursor](https://cursor.com/docs/context/rules), [Windsurf](https://docs.windsurf.com/windsurf/cascade/memories), [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/customize-copilot/configure-custom-instructions/add-repository-instructions-in-your-ide).
