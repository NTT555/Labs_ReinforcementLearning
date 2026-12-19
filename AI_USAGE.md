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

### Ngày: 2026-12-15 — Thành viên: [Lê Thị Cẩm Tú] (TV2)

- **Công cụ/model:** Jupyter Notebook, Python, ChatGPT (model không xác định).
- **AI hỗ trợ:** Tham khảo phương pháp ước lượng mô hình MDP, hỗ trợ xây dựng và chỉnh sửa một số đoạn code, xử lý lỗi và rà soát kết quả phần 4.2 trong `labs/lab01/lab01.ipynb`.
- **Thành viên thực hiện:** Triển khai và tích hợp phần ước lượng mô hình từ mẫu vào notebook; thực hiện thu thập dữ liệu, ước lượng P và R, chạy thực nghiệm với 4 và 8 bins trên hai cỡ mẫu 10.000 và 100.000. Kiểm tra, đối chiếu kết quả, phân tích các chỉ số đánh giá, hoàn thiện biểu đồ và nhận xét thực nghiệm.
- **Kiểm chứng: Đã Restart Kernel → Run All.** Toàn bộ 17 cell code chạy thành công, không có lỗi. Thu thập 100.000 transitions huấn luyện và 20.000 transitions kiểm tra. Kết quả cho thấy khi tăng số lượng mẫu, Coverage tăng và Common TVD giảm ở cả hai cấu hình rời rạc hóa. Reward MAE bằng 0 ở cả bốn cấu hình. Đã lưu bảng kết quả và biểu đồ trong notebook.
- **Còn tồn tại:** Độ phủ không gian trạng thái còn hạn chế do phương pháp lấy mẫu Random Agent. Chưa đánh giá hiệu quả chính sách khi tích hợp mô hình với Value Iteration và Policy Iteration.

## Lab 02

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.

## Lab 03

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.

## Lab 04

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.
