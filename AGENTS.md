# Quy tắc làm việc cho các bài thực hành Học tăng cường

Tệp này và README ở gốc dùng chung cho bốn bài độc lập: Lab01, Lab02, Lab03 và Lab04. Môi trường, thuật toán, siêu tham số, số episode và sản phẩm nộp được xác định riêng theo đề của từng bài.

## 1. Xác định phạm vi

- Xác định lab đang làm từ yêu cầu hoặc notebook được chọn. Mỗi `labs/labXX/` là một bài độc lập. Với thay đổi ở cấp workspace, giới hạn công việc trong các tệp và hành vi bị ảnh hưởng.
- Trước khi viết mã, đọc đề và tài liệu trong `labs/labXX/docs/`. Đề của lab quyết định thuật toán, môi trường, thí nghiệm và sản phẩm cần nộp. Tra giáo trình, slide và công thức trong `docs/` ở gốc khi cần.
- Giữ mã riêng, mô hình, checkpoint, biểu đồ và kết quả bên trong lab. Mỗi notebook phải chạy được mà không cần import từ lab khác, dùng output của lab khác hoặc chạy notebook khác trước.
- Chỉ sửa, chạy hoặc triển khai lab khác khi người dùng yêu cầu. Giữ nguyên các thay đổi ngoài phạm vi và phần việc của thành viên khác.

## 2. Lập kế hoạch và triển khai

- Với một bài mới, xác định câu hỏi, người đọc, đầu vào, đầu ra và cách đánh giá. Phác thảo các bước xử lý, dữ liệu truyền giữa chúng, mốc kiểm tra và rủi ro có thể làm sai kết quả.
- Chia bài thành các phần nhỏ. Trước hết xây dựng một luồng tối thiểu chạy được từ đầu vào đến đầu ra có kiểm tra cơ bản. Sau đó bổ sung từng thuật toán hoặc thí nghiệm theo đề.
- Mỗi yêu cầu cho AI cần nêu bối cảnh, một mục tiêu, phạm vi và dấu hiệu kiểm chứng được. Với từng thay đổi, thực hiện vòng lặp **Mô tả → Tạo → Rà soát → Chạy → Kiểm thử → Chỉnh cấu trúc khi cần → Commit**. Cập nhật tài liệu khi hành vi hoặc kết quả thay đổi.
- Đọc lại mã, giả định và nhận xét do AI tạo. Người thực hiện phải hiểu, giải thích được và kiểm chứng phần dùng trong bài trước khi nộp. Giữ nguyên số liệu đo được, kể cả khi kết quả khác dự đoán. Không bỏ phép thử để báo đạt.
- Khi gỡ lỗi, ghi hành vi mong đợi, hành vi thực tế, thông báo lỗi, cell hoặc đoạn mã, môi trường chạy và thay đổi gần nhất. Ưu tiên giả thuyết có bằng chứng, kiểm tra để phân biệt nguyên nhân rồi áp dụng bản sửa nhỏ nhất.

## 3. Tổ chức notebook và mã nguồn

- Với lab có câu hỏi cần trả lời theo đề, tập hợp câu trả lời trong `labs/labXX/report_labXX.md`, cùng thư mục với notebook. Không trả lời các câu hỏi đó trong notebook. Với mỗi câu trả lời dựa trên thực nghiệm, dẫn đến mục tương ứng trong notebook hoặc tệp kết quả trong `outputs/` của lab.
- Đặt toàn bộ thí nghiệm và phần giải thích cách thực hiện trong `labs/labXX/labXX.ipynb`. Tổ chức nội dung theo năm phần dưới đây, thêm tiểu mục cho các bài tập của lab:
  1. Thiết lập và đặt seed.
  2. Khởi tạo môi trường.
  3. Triển khai thuật toán.
  4. Vòng lặp huấn luyện, thu mẫu hoặc lập kế hoạch theo đề.
  5. Đánh giá và trực quan hóa, lưu biểu đồ vào `labs/labXX/outputs/`.
- Dùng lại tiện ích phù hợp trong `src/utils.py` và `src/plotting.py` cho việc chung như đặt seed hoặc vẽ biểu đồ. Thuật toán và hàm hỗ trợ riêng nằm trong notebook của lab. Sự tương đồng giữa hai bài chưa đủ để tách một tiện ích chung.
- Khi buộc phải sửa tiện ích dùng chung, giữ hành vi mà các nơi gọi đang dựa vào và kiểm tra phần bị ảnh hưởng. Giới hạn việc chạy lại trong phạm vi cần thiết, tránh huấn luyện lại lab khác.
- Dùng cell Markdown để giải thích bài. Chú thích hoặc docstring chỉ nên ghi mục đích, giả định hoặc lý do đã kiểm tra mà mã chưa thể hiện rõ. Đối chiếu chú thích cũ với mã và đề bài, sửa hoặc bỏ phần đã lỗi thời. Chỉ kết luận về tính đúng, hiệu năng hay hội tụ khi có bằng chứng.

## 4. Môi trường và khả năng tái lập

- Quản lý môi trường Python bằng Anaconda. Các thư viện chính gồm `numpy`, `gymnasium`, `matplotlib` và `torch` khi bài yêu cầu học tăng cường sâu.
- Ghi phụ thuộc chung trong `requirements.txt` ở gốc. Ghi và cài gói bổ sung cho lab cần dùng từ `labs/labXX/requirements.txt`. Tách môi trường Conda khi các phiên bản xung đột.
- Dùng phiên kernel riêng cho từng lab, với thư mục làm việc là thư mục lab. Tránh phụ thuộc vào trạng thái kernel của notebook khác và đường dẫn tuyệt đối riêng của một máy.
- Gọi `set_seed()` từ `src/utils.py` trong cell code đầu tiên. Sau khi tạo môi trường Gymnasium, gọi `env.reset(seed=seed)`. Nếu dùng `env.action_space.sample()`, gọi thêm `env.action_space.seed(seed)`.
- Đặt seed môi trường một lần khi khởi tạo. Các episode sau dùng `env.reset()`, trừ khi thiết kế thí nghiệm yêu cầu tái tạo trạng thái đầu, chẳng hạn để đánh giá các policy trên cùng tập seed.

## 5. Kiểm thử và tiêu chí hoàn thành

- Chọn phép kiểm tra phù hợp với thay đổi, gồm trường hợp thông thường, đầu vào sai, giá trị biên, nhánh lỗi và luồng tích hợp khi có liên quan. Kiểm tra lại hành vi cũ có thể bị ảnh hưởng.
- Với thí nghiệm có thu mẫu, nêu cách tách dữ liệu hoặc seed dùng để xây dựng mô hình và đánh giá. Kiểm tra rò rỉ dữ liệu, chọn mốc so sánh và chỉ số theo đề. Giải thích sai số, độ ổn định và giới hạn mà kết quả thực nghiệm cho thấy.
- Khi hoàn tất bài có thay đổi mã hoặc thí nghiệm, dùng **Restart Kernel → Run All** cho notebook của lab. Đối chiếu kết quả với đề, mở biểu đồ trong `outputs/` và giải thích phát hiện. Chỉ nhận xét về phần thực sự đã chạy.
- Với thay đổi chỉ liên quan tài liệu, đọc lại nội dung, kiểm tra đường dẫn, đối chiếu số liệu với nguồn đã lưu và rà soát diff. Trường hợp này không yêu cầu chạy notebook.
- Trước khi báo hoàn thành, kiểm tra yêu cầu đã đáp ứng, phép thử liên quan đã đạt, hành vi cũ được bảo toàn, diff đã được rà soát, tài liệu đã cập nhật và thay đổi đã được commit khi có Git. Ghi rõ phần còn thiếu bằng chứng.

## 6. Tài liệu và sử dụng AI

- README ở gốc cần giúp người đọc tìm được tổng quan, bài toán, chức năng, kiến trúc, cấu trúc thư mục, cách cài/chạy/kiểm thử, ví dụ đầu vào–đầu ra, kết quả, hạn chế và hướng cải tiến. Gắn số liệu với lab và phiên bản đã kiểm chứng.
- Hướng dẫn cài đặt và chạy trong README phải cho phép chọn bất kỳ bài nào trong bốn lab.
- Với mỗi lab chưa có kết quả đã kiểm chứng, README chỉ ghi yêu cầu theo đề và trạng thái “chưa có kết quả thực nghiệm”. Chỉ bổ sung ví dụ đầu ra, số liệu và nhận xét thực nghiệm sau khi đối chiếu với notebook đã chạy hoặc tệp kết quả của chính lab đó, kèm liên kết đến bằng chứng. Không điền số liệu giả định, kết quả tính tay hoặc đầu ra dự kiến thay cho kết quả thực nghiệm.
- Trong `AI_USAGE.md`, cập nhật đúng mục lab phụ trách và giữ các bản ghi khác. Ghi công cụ/model thực tế, mục đích của yêu cầu, phần mã hoặc nội dung AI hỗ trợ, quyết định và chỉnh sửa thủ công của thành viên, cách kiểm chứng, kết quả và giới hạn. Ghi rõ trạng thái chưa chạy, chạy một phần hoặc đã chạy toàn bộ từ kernel mới.
- Bảo vệ thông tin nhạy cảm khi soạn prompt, ghi nhật ký hoặc chia sẻ đầu ra. Không đưa mật khẩu, token, khóa riêng hay dữ liệu nhạy cảm vào prompt hoặc commit.
- `AGENTS.md` ở gốc là nguồn quy tắc chung duy nhất. Các tệp hướng dẫn riêng cho IDE trỏ về đây. Mở workspace từ thư mục gốc và nêu lab khi giao việc. Nếu chỉ mở thư mục lab hoặc công cụ chưa nạp quy tắc, đọc hoặc đính kèm `../../AGENTS.md`.

## 7. Git, commit và xét duyệt

- Tạo hoặc chuyển sang nhánh nhiệm vụ trước khi sửa. Đặt tên nhánh mới theo dạng `labXX/tên-nhiệm-vụ` cho công việc của một lab (ví dụ `lab02/q-learning`) hoặc `docs/tên-nhiệm-vụ` cho công việc tài liệu (ví dụ `docs/update-rules`). Không dùng tiền tố `codex/` cho nhánh mới.
- Mỗi commit ghi một thay đổi độc lập cùng nơi gọi và phép kiểm tra liên quan. Chỉ đưa phần việc của mình vào commit.
- Dùng mẫu `<loại>: <mô tả ngắn>` với `feat`, `fix`, `docs`, `refactor`, `test` hoặc `chore`. Ghi tên lab khi phù hợp, ví dụ `docs: cập nhật hướng dẫn chạy lab01`.
- Trước khi commit mã, chạy và kiểm tra hành vi bị ảnh hưởng. Nếu thiếu phụ thuộc hoặc tài nguyên, ghi phần chưa kiểm chứng và nguyên nhân trong nội dung commit. Đọc danh sách tệp và diff đã stage, kể cả output notebook, để phát hiện tệp ngoài phạm vi và thông tin nhạy cảm.
- Dùng `.gitignore` cho `.env`, cache và output lớn không cần thiết. Chỉ tạo `.env.example` với giá trị mẫu khi dự án thực sự dùng biến môi trường. Giữ các giáo trình và PDF đề bài cần thiết trong Git dù dung lượng lớn. Kiểm tra riêng các tệp đã được Git theo dõi vì thêm vào `.gitignore` không tự bỏ theo dõi.
- Chỉ push lên nhánh nhiệm vụ và mở Pull Request (PR) vào `main`. Trong PR, ghi mục đích, cách kiểm chứng, kết quả và giới hạn còn lại. Không commit hay push trực tiếp, force-push lên `main` hoặc vượt qua bảo vệ nhánh.
- Một thành viên khác phải rà soát và phê duyệt PR trước khi gộp. Tác tử không tự phê duyệt và chỉ gộp sau khi người bảo trì yêu cầu rõ ràng sau bước xét duyệt. Để GitHub chặn push trực tiếp, cấu hình bảo vệ nhánh hoặc bộ quy tắc đang hoạt động.
