# Quy tắc làm việc cho các bài thực hành Học tăng cường

Tệp này và README ở gốc dùng chung cho bốn bài độc lập Lab01, Lab02, Lab03 và Lab04. Mỗi đề xác định môi trường, thuật toán, siêu tham số, số episode và sản phẩm nộp. Chỉ áp dụng các quy tắc kỹ thuật liên quan đến bài đang làm.

## 01. Phạm vi và nguyên tắc làm việc

- `AGENTS.md` ở gốc là nguồn quy tắc chung duy nhất. Các tệp hướng dẫn riêng cho IDE trỏ về đây. Mở workspace từ thư mục gốc và nêu lab khi giao việc. Nếu chỉ mở thư mục lab hoặc công cụ chưa nạp quy tắc, đọc hoặc đính kèm `../../AGENTS.md`.
- Xác định lab từ yêu cầu hoặc notebook được chọn. Với thay đổi ở cấp workspace, giới hạn công việc trong các tệp và hành vi bị ảnh hưởng.
- Giữ mã riêng, mô hình, checkpoint, biểu đồ và kết quả bên trong lab. Mỗi notebook phải chạy được mà không cần import từ lab khác, dùng output của lab khác hoặc chạy notebook khác trước.
- Chỉ sửa, chạy hoặc triển khai lab khác khi người dùng yêu cầu. Giữ nguyên các thay đổi ngoài phạm vi và phần việc của thành viên khác.
- Với từng thay đổi, thực hiện vòng lặp **Mô tả → Tạo → Rà soát → Chạy → Kiểm thử → Chỉnh cấu trúc khi cần → Commit**. Cập nhật tài liệu khi hành vi hoặc kết quả thay đổi. Mục 12 quy định cách kiểm tra theo loại thay đổi.

## 02. Phân tích đề và tiêu chí hoàn thành

- Trước khi viết mã, đọc đề và tài liệu trong `labs/labXX/docs/`, README, notebook, cấu hình và mã liên quan. Tra giáo trình, slide và công thức trong `docs/` ở gốc khi cần.
- Xác định câu hỏi, người đọc, đầu vào, đầu ra và cách đánh giá. Đối chiếu từng yêu cầu và tiêu chí chấm với phần đã làm, phần còn thiếu và bằng chứng cần có trong cell, bảng, biểu đồ hoặc báo cáo.
- Nếu đề yêu cầu tự cài đặt, tự viết phần thuật toán đó. Chỉ dùng bản cài đặt của thư viện để đối chiếu khi đề cho phép.
- Nêu giả định cho chi tiết nhỏ còn thiếu. Hỏi lại khi thông tin thiếu có thể thay đổi mục tiêu, tính đúng đắn hoặc sản phẩm cần nộp.

## 03. Thiết kế kiến trúc và luồng dữ liệu

- Với bài mới, phác thảo luồng dữ liệu, trách nhiệm từng thành phần, mốc kiểm tra và rủi ro có thể làm sai kết quả. Một đoạn Markdown ngắn trong notebook là đủ cho bài nhỏ.
- Dùng luồng **mục tiêu → khảo sát môi trường → chuẩn bị observation và mẫu → khởi tạo → học hoặc lập kế hoạch → đánh giá → sử dụng policy** để kiểm tra thiết kế. Gộp, lặp hoặc bỏ bước theo đề. Với RL trực tuyến, thu mẫu và cập nhật có thể xen kẽ.
- Notebook điều phối thứ tự gọi. Mô tả cách các thành phần trao đổi dữ liệu theo mục 05. Phân biệt bước suy luận dùng policy để chọn action với toàn bộ vòng tương tác giữa agent và môi trường ở mục 08.
- Chia bài thành các phần nhỏ. Trước hết xây dựng một luồng tối thiểu chạy được từ đầu vào đến đầu ra có kiểm tra cơ bản. Sau đó bổ sung từng thuật toán hoặc thí nghiệm theo đề.

## 04. Thiết kế module, hàm và lớp

- Gom các thao tác cùng trách nhiệm vào một nơi. Dùng hàm cho các phép biến đổi độc lập. Dùng lớp khi cần giữ trạng thái, quản lý tài nguyên hoặc thay thế các cách triển khai có cùng giao diện. Xác định trạng thái, phương thức và phụ thuộc của lớp trước khi viết.
- Truyền cấu hình, dữ liệu, mô hình và môi trường qua tham số khi phù hợp. Hạn chế biến toàn cục và dùng lại cùng cách xử lý observation khi học và suy luận.
- Tách khởi tạo khỏi huấn luyện, đánh giá và ghi tệp. Giữ nguyên trọng số và Q-table đã học khi chuyển sang đánh giá. Suy ra kích thước đầu vào và đầu ra từ đặc tả môi trường hoặc dữ liệu đã kiểm tra.
- Dùng lại tiện ích phù hợp trong `src/utils.py` và `src/plotting.py` cho việc chung như đặt seed hoặc vẽ biểu đồ. Thuật toán và hàm hỗ trợ riêng nằm trong notebook của lab. Sự tương đồng giữa hai bài chưa đủ để tách một tiện ích chung.
- Khi buộc phải sửa tiện ích dùng chung, giữ hành vi mà các nơi gọi đang dựa vào và kiểm tra phần bị ảnh hưởng. Giới hạn việc chạy lại trong phạm vi cần thiết, tránh huấn luyện lại lab khác.

## 05. Input → Processing → Output

- Với hàm quan trọng, làm rõ đầu vào, phép xử lý, đầu ra, nơi dùng kết quả và trạng thái bị thay đổi tại chỗ. Nêu kiểu dữ liệu, kích thước và đơn vị khi chúng ảnh hưởng đến cách sử dụng.
- Khi thay đổi cách truyền dữ liệu, thử ít nhất một mẫu, batch hoặc transition thật qua các thành phần liên quan. Ví dụ, kiểm tra action do policy chọn bằng `env.action_space.contains(action)` trước khi thử `env.step(action)`.
- Khi đổi giao diện, rà soát cả nơi tạo lẫn nơi nhận dữ liệu. Nếu hàm cập nhật mô hình tại chỗ và trả về lịch sử học, đánh giá chính mô hình đã cập nhật.

## 06. Tổ chức notebook và phong cách code

Đặt toàn bộ thí nghiệm và giải thích cách thực hiện trong `labs/labXX/labXX.ipynb`. Giữ **năm phần** và thêm tiểu mục theo bài tập của từng đề.

1. Thiết lập và đặt seed.
2. Khởi tạo môi trường.
3. Triển khai thuật toán.
4. Vòng lặp huấn luyện, thu mẫu hoặc lập kế hoạch theo đề.
5. Đánh giá và trực quan hóa. Lưu hình vào `labs/labXX/outputs/figures/` và bảng vào `labs/labXX/outputs/tables/`.

- Với lab có câu hỏi cần trả lời theo đề, tập hợp câu trả lời trong `labs/labXX/report_labXX.md`, cùng thư mục với notebook. Không trả lời các câu hỏi đó trong notebook. Với mỗi câu trả lời dựa trên thực nghiệm, dẫn đến mục tương ứng trong notebook hoặc tệp kết quả trong `outputs/` của lab.
- Mỗi cell có một mục đích rõ ràng. Tách định nghĩa thuật toán, chạy thực nghiệm và đánh giá. Dùng cell Markdown để giải thích từng bước, đặt công thức gần phép tính và hiển thị kết quả ngay sau bước tạo ra chúng. Bảo đảm notebook chạy theo thứ tự từ trên xuống.
- Đặt tên biến, hàm và lớp bằng tiếng Anh rõ nghĩa. Viết Markdown và chú thích bằng tiếng Việt tự nhiên, dùng thuật ngữ RL nhất quán. Chú thích hoặc docstring chỉ ghi mục đích, giả định hoặc lý do đã kiểm tra mà mã chưa thể hiện rõ. Sửa hoặc bỏ chú thích lỗi thời sau khi đối chiếu với mã và đề.

## 07. Môi trường và khả năng tái lập

- Quản lý môi trường Python bằng Anaconda. Các thư viện chính gồm `numpy`, `gymnasium`, `matplotlib` và `torch` khi bài yêu cầu học tăng cường sâu.
- Ghi phụ thuộc chung trong `requirements.txt` ở gốc. Ghi và cài gói bổ sung cho lab cần dùng từ `labs/labXX/requirements.txt`. Tách môi trường Conda khi các phiên bản xung đột.
- Dùng phiên kernel riêng cho từng lab, với thư mục làm việc là thư mục lab. Dùng đường dẫn tương đối với `pathlib.Path`. Tránh phụ thuộc vào trạng thái kernel khác hoặc đường dẫn tuyệt đối riêng của một máy.
- Gom cấu hình ở đầu notebook. Ghi mã môi trường, phiên bản thư viện, nguồn dữ liệu nếu có, seed, siêu tham số và cách chạy lại. Đặt seed cho các nguồn ngẫu nhiên thực sự dùng và nêu giới hạn tái lập do thiết bị hoặc phép toán nếu có.
- Gọi `set_seed()` từ `src/utils.py` trong cell code đầu tiên. Sau khi tạo môi trường Gymnasium, gọi `env.reset(seed=seed)`. Nếu dùng `env.action_space.sample()`, gọi thêm `env.action_space.seed(seed)`.
- Đặt seed môi trường một lần khi khởi tạo. Các episode sau dùng `env.reset()`, trừ khi thiết kế thí nghiệm yêu cầu tái tạo trạng thái đầu, chẳng hạn để đánh giá các policy trên cùng tập seed.

## 08. Quy tắc riêng cho Reinforcement Learning

- Mô tả observation, action, reward, cách khởi tạo, điều kiện kết thúc và giới hạn bước. Phân biệt observation với trạng thái đầy đủ khi chỉ quan sát được một phần.
- Môi trường phản hồi action, agent chọn action và học, vòng lặp điều phối episode, phần đánh giá đo hiệu quả của policy. Có thể thể hiện các vai trò này bằng hàm hoặc cell.
- Với Gymnasium, ghi nhận `(obs, action, reward, next_obs, terminated, truncated)` trước khi gán `obs = next_obs`. Kết thúc episode khi `terminated or truncated`. Chọn cách dùng transition theo thuật toán, chẳng hạn cập nhật trực tiếp hoặc lưu vào replay buffer.
- Khi tính TD target, ngừng bootstrap nếu `terminated`. Nếu chỉ có `truncated` do giới hạn thời gian bên ngoài bài toán, dùng observation cuối trước khi reset để bootstrap khi thuật toán yêu cầu.
- Khi đánh giá, giữ cố định policy, dừng cập nhật tham số và ghi rõ cách chọn action. Báo cáo số episode, return trung bình, độ biến động và tỷ lệ thành công nếu đã định nghĩa tiêu chí thành công.

## 09. Quy tắc riêng cho Deep Learning

Áp dụng khi bài dùng mạng nơ-ron, chẳng hạn phần xấp xỉ hàm Q của Lab03 và DQN của Lab04.

- Trước khi huấn luyện dài, thử một batch. Kiểm tra shape, dtype, device, miền giá trị, đầu ra của mạng và target. Chạy một bước cập nhật, kiểm tra loss hữu hạn và gradient hữu hạn trên các tham số cần học. Nếu mạng không học, thử trên tập rất nhỏ để khoanh vùng lỗi.
- Khi đánh giá thông thường với PyTorch, dùng `model.eval()` cùng `torch.no_grad()` hoặc `torch.inference_mode()`. Chuyển về `model.train()` khi tiếp tục học.
- Nếu chọn checkpoint tốt nhất, ghi rõ chỉ số, chiều tối ưu và bước hoặc episode đã chọn. Nạp đúng checkpoint trước khi kiểm thử cuối.

## 10. Quản lý thí nghiệm và đánh giá

- Chạy thử quy mô nhỏ trước thí nghiệm tốn tài nguyên và phân biệt kết quả chạy thử với kết quả đầy đủ. Chọn mốc so sánh, chỉ số theo đề và ghi rõ ngân sách huấn luyện hoặc thu mẫu. Khi so sánh, giữ cùng điều kiện đánh giá và ghi rõ yếu tố thay đổi.
- Nêu cách tách dữ liệu, episode hoặc seed dùng để xây dựng mô hình và đánh giá cuối. Khi cần chọn cấu hình, dùng tập kiểm chứng hoặc nhóm seed riêng. Nếu đã dùng tập kiểm thử cuối để điều chỉnh, công khai giới hạn đó.
- Kiểm tra rò rỉ dữ liệu. Khi chia tập trải nghiệm, tránh để cùng mẫu gốc xuất hiện ở nhiều tập. Nếu có bộ biến đổi học từ dữ liệu, chỉ khớp tham số trên tập huấn luyện rồi dùng lại khi đánh giá và suy luận.
- Giữ nguyên dữ liệu gốc. Khi đã có bộ kết quả tham chiếu, lưu riêng để lần chạy mới không ghi đè, như `labs/lab01/outputs/reference/`.
- Khi cần bàn giao mô hình để tái sử dụng, lưu kèm cấu hình, cách xử lý observation và ánh xạ action cần thiết. Nạp lại và thử một đầu vào hợp lệ đến bước chọn action.

## 11. Trực quan hóa và phân tích kết quả

- Bảng so sánh cần chỉ rõ thuật toán, dữ liệu hoặc episode đánh giá, chỉ số, đơn vị và chiều tốt hơn nếu có.
- Chọn biểu đồ theo câu hỏi của đề. Ghi tên trục, đơn vị, chú giải và cửa sổ làm mượt nếu có. Phân biệt đường học trong huấn luyện với chuỗi reward khi đánh giá policy cố định.
- Nhận xét theo trình tự **số liệu → so sánh → giải thích có căn cứ → hạn chế**. Phân biệt giả thuyết với nguyên nhân đã kiểm chứng. Giải thích sai số và độ ổn định. Chỉ kết luận về tính đúng, hiệu năng hay hội tụ trong điều kiện có bằng chứng.

## 12. Kiểm thử và tiêu chí bàn giao

- Chọn phép kiểm tra phù hợp với thay đổi, gồm trường hợp thông thường, đầu vào sai, giá trị biên, nhánh lỗi và luồng tích hợp khi có liên quan. Kiểm tra lại hành vi cũ có thể bị ảnh hưởng.
- Khi gỡ lỗi, ghi hành vi mong đợi, hành vi thực tế, thông báo lỗi, cell hoặc đoạn mã, môi trường chạy và thay đổi gần nhất. Ưu tiên giả thuyết có bằng chứng, kiểm tra để phân biệt nguyên nhân rồi áp dụng bản sửa nhỏ nhất.
- Khi hoàn tất bài có thay đổi mã hoặc thí nghiệm, dùng **Restart Kernel → Run All** cho notebook của lab. Đối chiếu kết quả với đề, mở biểu đồ trong `outputs/` và giải thích phát hiện. Chỉ nhận xét về phần thực sự đã chạy.
- Với thay đổi chỉ liên quan tài liệu, đọc lại nội dung, kiểm tra đường dẫn, đối chiếu số liệu với nguồn đã lưu và rà soát diff. Trường hợp này không yêu cầu chạy notebook.
- Trước khi bàn giao, đối chiếu từng yêu cầu đã xác định ở mục 02 với bằng chứng thực tế. Kiểm tra các phép thử liên quan đã đạt, hành vi cũ được bảo toàn, diff đã được rà soát, tài liệu đã cập nhật và thay đổi đã được commit khi có Git.
- Tóm tắt phần đã làm, cách chạy, phép kiểm tra, kết quả thực tế và phần chưa xác minh. Nếu bị chặn, nêu nguyên nhân và bước cụ thể còn thiếu.

## 13. Tài liệu và sử dụng AI

- README ở gốc cần giúp người đọc tìm được tổng quan, bài toán, chức năng, kiến trúc, cấu trúc thư mục, cách cài/chạy/kiểm thử, ví dụ đầu vào–đầu ra, kết quả, hạn chế và hướng cải tiến. Gắn số liệu với lab và phiên bản đã kiểm chứng. Hướng dẫn cài đặt và chạy phải cho phép chọn bất kỳ bài nào trong bốn lab.
- Với mỗi lab chưa có kết quả đã kiểm chứng, README chỉ ghi yêu cầu theo đề và trạng thái “chưa có kết quả thực nghiệm”. Chỉ bổ sung ví dụ đầu ra, số liệu và nhận xét thực nghiệm sau khi đối chiếu với notebook đã chạy hoặc tệp kết quả của chính lab đó, kèm liên kết đến bằng chứng. Không điền số liệu giả định, kết quả tính tay hoặc đầu ra dự kiến thay cho kết quả thực nghiệm.
- Mỗi yêu cầu cho AI cần nêu bối cảnh, một mục tiêu, phạm vi và dấu hiệu kiểm chứng được.
- Đọc lại mã, giả định và nhận xét do AI tạo. Người thực hiện phải hiểu, giải thích được và kiểm chứng phần dùng trong bài trước khi nộp. Giữ nguyên số liệu đo được, kể cả khi kết quả khác dự đoán. Không bỏ phép thử để báo đạt.
- Trong `AI_USAGE.md`, cập nhật đúng mục lab phụ trách và giữ các bản ghi khác. Ghi công cụ/model thực tế, mục đích của yêu cầu, phần mã hoặc nội dung AI hỗ trợ, quyết định và chỉnh sửa thủ công của thành viên, cách kiểm chứng, kết quả và giới hạn. Ghi rõ trạng thái chưa chạy, chạy một phần hoặc đã chạy toàn bộ từ kernel mới.
- Bảo vệ thông tin nhạy cảm khi soạn prompt, ghi nhật ký hoặc chia sẻ đầu ra. Không đưa mật khẩu, token, khóa riêng hay dữ liệu nhạy cảm vào prompt, mã, notebook, log hoặc commit.

## 14. Git, commit và xét duyệt

- Tạo hoặc chuyển sang nhánh nhiệm vụ trước khi sửa. Đặt tên nhánh mới theo dạng `labXX/tên-nhiệm-vụ` cho công việc của một lab (ví dụ `lab02/q-learning`) hoặc `docs/tên-nhiệm-vụ` cho công việc tài liệu (ví dụ `docs/update-rules`). Không dùng tiền tố `codex/` cho nhánh mới.
- Mỗi commit ghi một thay đổi độc lập cùng nơi gọi và phép kiểm tra liên quan. Chỉ đưa phần việc của mình vào commit.
- Dùng mẫu `<loại>: <mô tả ngắn>` với `feat`, `fix`, `docs`, `refactor`, `test` hoặc `chore`. Ghi tên lab khi phù hợp, ví dụ `docs: cập nhật hướng dẫn chạy lab01`.
- Trước khi commit mã, chạy và kiểm tra hành vi bị ảnh hưởng. Nếu thiếu phụ thuộc hoặc tài nguyên, ghi phần chưa kiểm chứng và nguyên nhân trong nội dung commit. Đọc danh sách tệp và diff đã stage, kể cả output notebook, để phát hiện tệp ngoài phạm vi và thông tin nhạy cảm.
- Dùng `.gitignore` cho `.env`, cache và output lớn không cần thiết. Chỉ tạo `.env.example` với giá trị mẫu khi dự án thực sự dùng biến môi trường. Giữ các giáo trình và PDF đề bài cần thiết trong Git dù dung lượng lớn. Kiểm tra riêng các tệp đã được Git theo dõi vì thêm vào `.gitignore` không tự bỏ theo dõi.
- Chỉ push lên nhánh nhiệm vụ và mở Pull Request (PR) vào `main`. Trong PR, ghi mục đích, cách kiểm chứng, kết quả và giới hạn còn lại. Không commit hay push trực tiếp, force-push lên `main` hoặc vượt qua bảo vệ nhánh.
- Một thành viên khác phải rà soát và phê duyệt PR trước khi gộp. Tác tử không tự phê duyệt và chỉ gộp sau khi người bảo trì yêu cầu rõ ràng sau bước xét duyệt. Để GitHub chặn push trực tiếp, cấu hình bảo vệ nhánh hoặc bộ quy tắc đang hoạt động.
