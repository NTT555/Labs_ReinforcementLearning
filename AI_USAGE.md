# AI Usage Log

## Cách ghi nhận

- Thêm một bản ghi sau mỗi phần việc có ý nghĩa vào mục workspace hoặc lab tương ứng; không cần lưu toàn bộ hội thoại hay từng prompt.
- Chỉ cập nhật phần mình phụ trách, giữ nguyên bản ghi của các thành viên khác.
- Ghi công cụ/model thực tế; nếu không biết model thì ghi "không xác định". Không tự điền đóng góp hoặc kết quả kiểm chứng của người khác.
- Kiểm chứng phải nêu trạng thái: **chưa chạy**, **đã chạy một phần**, hoặc **đã Restart Kernel → Run All**, kèm kết quả và giới hạn thực tế. Kiểm tra cấu trúc file không đồng nghĩa đã chạy notebook.

## Mẫu bản ghi

Sao chép mẫu vào mục cần cập nhật; các ô trong ngoặc vuông chưa phải công việc đã thực hiện.

```markdown
### Ngày: [YYYY-MM-DD] — Thành viên: [tên]
- Công cụ/model: [IDE hoặc công cụ AI, model nếu biết]
- AI hỗ trợ: [mục đích và file, hàm hoặc phần notebook liên quan]
- Thành viên thực hiện: [quyết định, chỉnh sửa, phân tích thực tế]
- Kiểm chứng: [trạng thái, đã chạy gì và kết quả; hoặc chưa chạy]
- Còn tồn tại: [phần chưa kiểm tra hoặc vấn đề cần xử lý]
```

## Thiết lập workspace

### Ngày ghi nhận: 2026-12-12 — Thành viên: [bổ sung người phụ trách]
- Công cụ/model: Codex desktop; model không ghi nhận trong bản log này.
- AI hỗ trợ: rà soát cấu trúc và tiện ích `src/`; tạo notebook khung cùng thư mục `docs/`, `outputs/` cho Lab 02–04 dựa trên Lab 01; cập nhật rules, hướng dẫn sử dụng nhiều IDE và mẫu ghi nhận AI; hỗ trợ khởi tạo Git và đưa tài liệu lên repo.
- Thành viên thực hiện: cung cấp đề Lab 01–04, giáo trình và yêu cầu về cấu trúc, tính độc lập giữa các lab, comment và quy trình Git. Các chỉnh sửa thủ công khác cần người thực hiện bổ sung.
- Kiểm chứng: đã kiểm tra cấu trúc JSON và cú pháp code của notebook khung khi tạo, kiểm tra diff tài liệu và trạng thái Git sau các lần push. Chưa chạy notebook hoặc thí nghiệm RL.
- Còn tồn tại: chưa kiểm chứng môi trường Conda, việc tự nạp rules trên từng IDE hoặc hành vi khi chạy các tiện ích; chưa có kết quả huấn luyện để đánh giá.

## Lab 01

### Ngày: 2026-12-14 — Thành viên: [người phụ trách bổ sung tên]
- Công cụ/model: Codex desktop; model không ghi nhận trong bản log này.
- AI hỗ trợ: kiểm tra notebook đã lưu; triển khai riêng bài 1-2 trong `labs/lab01/lab01.ipynb`: Setup & Seed, kiểm tra thư viện, khảo sát một bước trên CartPole-v1/MountainCar-v0 và bảng trả lời câu hỏi. Tạo environment Conda `rl_labs` Python 3.10, cài từ `requirements.txt` và đăng ký lại kernel cùng tên trỏ đúng environment.
- Thành viên thực hiện: người dùng xác định phạm vi bài 1-2 và yêu cầu thực hiện sau phần hướng dẫn; các chỉnh sửa thủ công cần người thực hiện xác nhận, bổ sung.
- Kiểm chứng: đã chạy toàn bộ 3 cell code của phần bài 1-2 trong kernel `rl_labs` mới, tương đương Restart Kernel → Run All. Import thành công NumPy 2.2.6, Matplotlib 3.10.9, Gymnasium 1.4.0. Assertion đạt cho observation/action, reward bước mẫu và giới hạn episode: CartPole 4 chiều/2 action/+1/500 bước; MountainCar 2 chiều/3 action/-1/200 bước.
- Còn tồn tại: chỉ khảo sát một bước mỗi môi trường, chưa chạy kiểm tra mọi trường hợp kết thúc. Chưa thực hiện bài 3-5, chưa có kết quả Random Agent 100 episode hoặc DP.

### Ngày: 2026-12-14 — Thành viên: [người phụ trách bổ sung tên]
- Công cụ/model: Codex desktop; model không ghi nhận trong bản log này.
- AI hỗ trợ: thêm ví dụ lấy mẫu 10 hành động liên tiếp trên từng môi trường CartPole-v1/MountainCar-v0 và Markdown giải thích seed, hành động lặp lại và sự khác biệt giữa `sample()` với `step()`.
- Thành viên thực hiện: người dùng yêu cầu bổ sung ví dụ sau khi tìm hiểu ý nghĩa hành động 0; các chỉnh sửa thủ công chưa được xác nhận.
- Kiểm chứng: đã chạy lại toàn bộ 4 cell code trong kernel `rl_labs` mới. Mỗi môi trường trả đủ 10 hành động và tất cả thuộc action space; output đã lưu trong notebook.
- Còn tồn tại: ví dụ chỉ lấy mẫu hành động, không thực hiện thêm bước môi trường hoặc huấn luyện agent.

## Lab 02

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.

## Lab 03

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.

## Lab 04

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.
