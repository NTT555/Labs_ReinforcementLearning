# AI Usage Log

## Cách ghi nhận

- Thêm một bản ghi sau mỗi phần việc có ý nghĩa vào mục workspace hoặc lab tương ứng; không cần lưu toàn bộ hội thoại hay từng prompt.
- Chỉ cập nhật phần mình phụ trách, giữ nguyên bản ghi của các thành viên khác.
- Ghi công cụ/model thực tế; nếu không biết model thì ghi "chưa xác định". Không tự điền đóng góp hoặc kết quả kiểm chứng của người khác.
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

### Ngày: 2026-12-12 — Thành viên: Trung
- Công cụ/model: Codex desktop; model chưa xác định.
- AI hỗ trợ: rà soát cấu trúc và tiện ích `src/`; tạo notebook khung cùng thư mục `docs/`, `outputs/` cho Lab 02–04 dựa trên Lab 01; cập nhật rules, hướng dẫn sử dụng nhiều IDE và mẫu ghi nhận AI; hỗ trợ khởi tạo Git và đưa tài liệu lên repo.
- Thành viên thực hiện: cung cấp đề Lab 01–04, giáo trình và yêu cầu về cấu trúc, tính độc lập giữa các lab, comment và quy trình Git. Các chỉnh sửa thủ công khác: chưa xác định.
- Kiểm chứng: chưa chạy notebook hoặc thí nghiệm RL. Đã kiểm tra cấu trúc JSON và cú pháp code của notebook khung khi tạo, kiểm tra diff tài liệu và trạng thái Git sau các lần push.
- Còn tồn tại: chưa kiểm chứng môi trường Conda, việc tự nạp rules trên từng IDE hoặc hành vi khi chạy các tiện ích; chưa có kết quả huấn luyện để đánh giá.

### Ngày: 2026-12-22 — Thành viên: Trung
- Công cụ/model: Codex desktop (GPT-6).
- AI hỗ trợ: tạo khung báo cáo Lab02–Lab04 theo câu hỏi trong từng đề. Cập nhật cấu trúc tệp, ví dụ rời rạc hóa và kết quả Lab01 trong README.
- Thành viên thực hiện: yêu cầu chỉ cập nhật số liệu cho Lab01 và xem lại thay đổi trước khi push.
- Kiểm chứng: chưa chạy lại notebook trong lần sửa tài liệu này. Số liệu Lab01 được đối chiếu với bộ output ở commit `f4a4c90`. Ba báo cáo mới chỉ liệt kê câu hỏi.

### Ngày 2026-12-29 — Chuẩn hóa workspace
- Công cụ/model: Codex desktop (GPT-6).
- AI hỗ trợ: tổ chức đầu ra, bổ sung prepare_output_dirs trong src/utils.py, mở rộng plot_rewards, viết kiểm thử và cập nhật README.
- Thành viên yêu cầu chuẩn hóa cả bốn lab và giữ nguyên thuật toán cùng số liệu Lab01. Chưa ghi nhận chỉnh sửa thủ công trong lần chuẩn hóa này.
- Kiểm chứng: ba kiểm thử tiện ích đạt. Đã kiểm tra đường dẫn từ gốc, từ từng thư mục lab và khi mở sai thư mục. Đã chạy toàn bộ bốn notebook từ các kernel mới của môi trường Conda rl_labs.
- Giới hạn: môi trường kiểm tra chưa có PyTorch. Lab02–04 mới có mã thiết lập và kiểm tra môi trường.

### Ngày 2026-12-30 — Hợp nhất quy tắc workspace
- Công cụ/model: Codex desktop (GPT-6).
- Thành viên yêu cầu chọn lọc các quy tắc còn thiếu từ `AGENT.md`, giữ quy định riêng của workspace và tránh lặp. Chưa ghi nhận chỉnh sửa thủ công trong lần hợp nhất.
- AI hỗ trợ sắp xếp `AGENTS.md` thành 14 mục, bổ sung cách kiểm tra luồng dữ liệu, thuật toán RL, mạng nơ-ron và kết quả thực nghiệm. Luồng 7 bước dùng để rà thiết kế, notebook giữ 5 phần.
- Kiểm chứng: đối chiếu hai tài liệu, kiểm tra cấu trúc, đường dẫn và diff. Chưa chạy notebook vì chỉ sửa tài liệu.

## Lab 01

### Ngày: 2026-12-14 — Thành viên: Trung
- Công cụ/model: Codex desktop; model chưa xác định.
- AI hỗ trợ: kiểm tra notebook đã lưu; triển khai riêng bài 1-2 trong `labs/lab01/lab01.ipynb`: Setup & Seed, kiểm tra thư viện, khảo sát một bước trên CartPole-v1/MountainCar-v0 và bảng trả lời câu hỏi. Tạo environment Conda `rl_labs` Python 3.10, cài từ `requirements.txt` và đăng ký lại kernel cùng tên trỏ đúng environment.
- Thành viên thực hiện: người dùng xác định phạm vi bài 1-2 và yêu cầu thực hiện sau phần hướng dẫn; các chỉnh sửa thủ công: chưa xác định.
- Kiểm chứng: đã chạy một phần. Đã chạy toàn bộ 3 cell code của phần bài 1-2 trong kernel `rl_labs` mới, tương đương Restart Kernel → Run All. Import thành công NumPy 2.2.6, Matplotlib 3.10.9, Gymnasium 1.4.0. Assertion đạt cho observation/action, reward bước mẫu và giới hạn episode: CartPole 4 chiều/2 action/+1/500 bước; MountainCar 2 chiều/3 action/-1/200 bước.
- Còn tồn tại: chỉ khảo sát một bước mỗi môi trường, chưa chạy kiểm tra mọi trường hợp kết thúc. Chưa thực hiện bài 3-5, chưa có kết quả Random Agent 100 episode hoặc DP.

### Ngày: 2026-12-15 — Thành viên: Trịnh Đình Văn
- Công cụ/model: Visual Studio Code, Jupyter Notebook, ChatGPT (GPT-6.2).
- AI hỗ trợ: soạn phần mô tả MDP của CartPole-v1 tại mục 4.1 trong `labs/lab01/lab01.ipynb`, gồm trạng thái, hành động, phần thưởng và điều kiện kết thúc. Viết hàm `mdp_encode` bằng NumPy để chuyển quan sát liên tục thành mã trạng thái rời rạc, lập bảng chỉ số và ước tính bộ nhớ cần cho bảng chuyển trạng thái P. Hướng dẫn xử lý lỗi thiếu `pygame`.
- Thành viên thực hiện: thiết lập kernel `rl_labs` với Python 3.10, chọn hai cấu hình 4 và 8 bin cho mỗi biến, tích hợp các cell vào mục 4.1 và kiểm tra mã trạng thái trên cùng một quan sát mẫu. Đã push phần MDP lên nhánh `lab01/mdp` tại commit `6e9cf34`.
- Kiểm chứng: đã Restart Kernel → Run All toàn bộ notebook bằng kernel `rl_labs` sau khi cài `pygame`, không có lỗi thực thi. Với 4 bin mỗi biến, có 256 trạng thái và mã mẫu là 105. Với 8 bin mỗi biến, có 4.096 trạng thái và mã mẫu là 1827. Bước thử với seed 42 cho `reward = 1.0`, `terminated = False` và `truncated = False`. Theo tính toán lý thuyết, bảng P dạng đặc dùng `float64` cần lần lượt 1 MiB và 256 MiB.
- Còn tồn tại: chưa đo bộ nhớ thực tế của bảng P. Cần đối chiếu cấu hình rời rạc hóa với quy ước chung của nhóm.

### Ngày: 2026-12-15 — Thành viên: Lê Thị Cẩm Tú
- Công cụ/model: Jupyter Notebook, Python, ChatGPT (model chưa xác định).
- AI hỗ trợ: Tham khảo phương pháp ước lượng mô hình MDP, hỗ trợ xây dựng và chỉnh sửa một số đoạn code, xử lý lỗi và rà soát kết quả phần 4.2 trong `labs/lab01/lab01.ipynb`.
- Thành viên thực hiện: Triển khai và tích hợp phần ước lượng mô hình từ mẫu vào notebook; thực hiện thu thập dữ liệu, ước lượng P và R, chạy thực nghiệm với 4 và 8 bins trên hai cỡ mẫu 10.000 và 100.000. Kiểm tra, đối chiếu kết quả, phân tích các chỉ số đánh giá, hoàn thiện biểu đồ và nhận xét thực nghiệm.
- Kiểm chứng: đã Restart Kernel → Run All. Toàn bộ 17 cell code chạy thành công, không có lỗi. Thu thập 100.000 transitions huấn luyện và 20.000 transitions kiểm tra. Kết quả cho thấy khi tăng số lượng mẫu, Coverage tăng và Common TVD giảm ở cả hai cấu hình rời rạc hóa. Reward MAE bằng 0 ở cả bốn cấu hình. Đã lưu bảng kết quả và biểu đồ trong notebook.
- Còn tồn tại: Độ phủ không gian trạng thái còn hạn chế do phương pháp lấy mẫu Random Agent. Chưa đánh giá hiệu quả chính sách khi tích hợp mô hình với Value Iteration và Policy Iteration.

### Ngày: 2026-12-15 — Thành viên: Tuấn Tú
- Công cụ/model: Codex desktop (GPT-6), Jupyter Notebook, Python 3.11.15 và Gymnasium 1.4.0.
- AI hỗ trợ: Viết phần Value Iteration (TV3) cho CartPole-v1, từ thu thập mẫu, ước lượng P và R đến cập nhật giá trị theo phương trình Bellman, trích xuất và đánh giá chính sách. Ghép 16 ô vào `labs/lab01/lab01.ipynb` sau Bài 3 và đẩy notebook cùng 5 tệp kết quả `vi_*` lên nhánh `lab01/value-iteration` (commit `d7d6b07`).
- Thành viên thực hiện: Chọn nhiệm vụ TV3, chỉnh sửa phần trình bày, chạy lại notebook và kiểm tra kết quả đã lưu. Đối chiếu với phân công nhóm và yêu cầu giữ nguyên các ô Bài 1–3 trong notebook chung.
- Kiểm chứng: đã Restart Kernel → Run All trên bản sao của notebook 33 ô bằng kernel `rl_labs`. Với 100.000 bước chuyển, seed 42 và 10 bin mỗi chiều, VI đạt ngưỡng Δ < 10⁻⁶ sau 1.376 lượt quét. Lần chạy đã lưu mất 0,5369 giây cho VI và trích chính sách. Tổng thưởng trung bình đạt 164,50, độ lệch chuẩn 58,62 trên 100 episode (seed 10000–10099).
- Còn tồn tại: Dữ liệu chỉ phủ 1.501/20.000 cặp trạng thái và hành động. Chính sách dùng hành động dự phòng ở 665/16.450 bước đánh giá. Đây là kết quả riêng của TV3. Khi so sánh VI với PI, dùng kết quả chạy cùng cấu hình của nhóm.

### Ngày: 2026-12-15 — Thành viên: Nguyễn Phước Thuận
- Công cụ/model: ChatGPT (GPT-6.2).
- AI hỗ trợ: Phân tích đề bài, hướng dẫn thiết lập môi trường Conda và Git, xây dựng mô hình MDP từ samples, triển khai Policy Evaluation và Policy Improvement, đánh giá chính sách trên CartPole-v1, trực quan hóa và kiểm tra Notebook.
- Thành viên thực hiện: Thiết lập môi trường Python, tạo nhánh cá nhân, bổ sung các cell Policy Iteration vào Notebook, chạy thực nghiệm, kiểm tra kết quả và lưu các sản phẩm đầu ra.
- Kiểm chứng: đã chạy một phần. Đã chạy các cell của phần Policy Iteration thành công. Thuật toán hội tụ sau 8 vòng cải thiện chính sách và 7.021 lượt quét đánh giá. Reward trung bình đạt 176,80 điểm trên 500 episodes.
- Còn tồn tại: Độ bao phủ của mô hình MDP còn thấp. Cần đối chiếu cấu hình thực nghiệm với các thành viên phụ trách Value Iteration và phần so sánh tổng hợp.

### Ngày: 2026-12-15 — Thành viên: Cao Lê Tường Vy
- Công cụ/model: Visual Studio Code, Jupyter Notebook, Claude Sonnet 5.
- AI hỗ trợ: Phân tích đề bài, giải thích yêu cầu nhiệm vụ và gợi ý cách trình bày bảng so sánh VI, PI và Random.
- Thành viên thực hiện: Đọc và kiểm tra notebook Lab01 của nhóm; bổ sung các cell thực nghiệm so sánh VI, PI và Random tại mục 4.5; chạy lại notebook bằng kernel `rl_labs`; thu thập và tổng hợp kết quả reward trung bình, độ lệch chuẩn, số lượt quét, thời gian thực thi và bộ nhớ; phân tích kết quả, viết nhận xét và kiểm tra các thay đổi trước khi commit lên nhánh cá nhân.
- Kiểm chứng: đã Restart Kernel → Run All trong kernel `rl_labs` (Python 3.10.22). Random 21,85 ± 11,07; VI và PI cùng đạt 173,10; VI 1.376 lượt quét; PI 8 vòng cải thiện, 7.021 lượt quét; thời gian khoảng 0,32 s (VI) và 0,17 s (PI) trên máy thực nghiệm. Giới hạn: chỉ một bộ dữ liệu (seed 42); thời gian phụ thuộc máy và cách cài đặt.
- Còn tồn tại: Biên vận tốc ±3,0/±3,5, 500 episode và seed đánh giá 10000 là lựa chọn của phần thực nghiệm, cần nhóm xác nhận. Notebook TV3 và TV4 đang sử dụng cấu hình khác nhau nên số liệu không so sánh trực tiếp với bảng này.

### Ngày: 2026-12-15 — Thành viên: Nguyễn Ngọc Lan Tường
- Công cụ/model: Claude Code (desktop), model Claude Opus 5.5.
- AI hỗ trợ: đọc đề Lab 1, bảng phân công Lab01 và nhánh của TV1–TV5; viết mục "5. Bài 5 · Phân tích bản chất thuật toán (TV6)" trong `labs/lab01/lab01.ipynb`: bảng số liệu nguồn, cell tính kích thước bảng P và độ phủ tối đa, cell đo một lượt quét VI trên mô hình thưa giả lập khoảng 100.000 trạng thái, biểu đồ `labs/lab01/outputs/analysis_dp_scaling.png` và trả lời 5 câu hỏi.
- Thành viên thực hiện: giao phạm vi Bài 5 theo bảng phân công và yêu cầu làm đúng lưu ý chung của nhóm; cần đọc lại và xác nhận nội dung phân tích.
- Kiểm chứng: đã Restart Kernel → Run All bằng nbconvert với kernel `rl_labs` (venv Python 3.13, NumPy 2.5.5, Matplotlib 3.11.2, Gymnasium 1.4.0 do Conda trên máy bị lỗi), không có lỗi; số liệu Bài 3 tái lập đúng (21.59 và -200.00). Chỉ giữ output mới của các cell Bài 5, output của các phần khác giữ nguyên như trên nhánh gốc. Thời gian một lượt quét dao động 8–24 ms giữa các lần chạy.
- Còn tồn tại: số liệu TV1–TV5 được chép tay từ output trên nhánh của họ (TV2 `44d7897`, TV5 `504333f`), chưa chạy lại. So sánh VI, PI, Random dùng thí nghiệm chung của TV5; số liệu riêng của TV3, TV4 khác cấu hình nên chỉ dùng cho độ phủ và tỷ lệ bước rơi vào ô chưa có mẫu. Kết quả TV5 dựa trên một seed lấy mẫu.

### Ngày: 2026-12-16 — Thành viên: Trung
- Công cụ/model: Codex desktop (model chưa xác định).
- AI hỗ trợ: phạm vi người dùng yêu cầu gồm đối chiếu đề, giữ đóng góp của từng phần, chạy lại notebook và cập nhật PR #6.
- Thành viên thực hiện: phần chỉnh sửa thủ công cụ thể chưa xác định. Các thay đổi chung đã ghi nhận: dùng chung bộ mã hóa, mô hình ước lượng và tập đánh giá cho VI/PI. Bổ sung reward trong Bài 2, khai báo pandas cho lab, bỏ ảnh động và số liệu chép tay. Giữ các phần MDP, ước lượng mô hình, VI, PI, so sánh và phân tích.
- Kiểm chứng: đã Restart Kernel → Run All. Kernel mới `rl_labs` chạy hết 55 ô (29 ô code). Đánh giá 500 episode cho mỗi policy trên cùng bộ seed. Độ lệch chuẩn mô tả biến động giữa các episode với một seed thu mẫu.
- Còn tồn tại: chưa xác định.

### Ngày: 2026-12-22 — Thành viên: Trung
- Công cụ/model: Codex desktop (GPT-6).
- AI hỗ trợ: đối chiếu 22 câu hỏi với báo cáo và notebook Lab01. Bổ sung chi tiết về MountainCar, tổng reward và đường trung bình trượt của VI/PI vào báo cáo. Bỏ 9 cell Markdown trả lời câu hỏi hoặc nhận xét kết quả.
- Thành viên thực hiện: người dùng yêu cầu tập trung câu trả lời trong báo cáo và giữ phần thực nghiệm trong notebook.
- Kiểm chứng: chưa chạy lại notebook trong lần chỉnh tài liệu này. Đã đối chiếu với output lưu sẵn và kiểm tra 61 cell code, bao gồm output, giống hệt bản trên đĩa trước khi sửa.

### Ngày: 2026-12-23 — Thành viên: Trung
- Công cụ/model: Codex desktop (GPT-6), kernel Conda `rl_labs`.
- AI hỗ trợ: đổi cấu hình thu mẫu của Lab01, chạy toàn bộ notebook, xuất hình và bảng, đối chiếu báo cáo và README với output tại commit `10b8da4`.
- Thành viên thực hiện: chọn 30 mẫu cho mỗi cặp trạng thái–hành động sau khi xem lần chạy thử và yêu cầu xem kết quả trước khi push.
- Kiểm chứng: đã Restart Kernel → Run All. Cả 61 cell code chạy thành công. Mô hình dùng 600.000 transitions ở seed 42, kiểm chứng trên 600.000 transitions ở seed 43. TVD trung bình là 0,2427. VI và PI đều đạt reward trung bình 344,32 và thành công 14/100 episode trên cùng tập seed 2026–2125.
- Giới hạn: mới đánh giá một seed xây dựng mô hình. Thời gian và bộ nhớ đỉnh là số đo của lần chạy này.

### Ngày 2026-12-29 — Chuẩn hóa workspace
- Công cụ/model: Codex desktop (GPT-6).
- AI hỗ trợ: bố trí lại năm phần, gom mô phỏng và biểu đồ lặp, đặt seed cho môi trường thu mẫu và action khi minh họa, tự lưu 11 PNG và 5 CSV. Đã chuyển 16 tệp gốc sang outputs/reference/ và cập nhật liên kết báo cáo.
- Thành viên yêu cầu bảo toàn thuật toán và kết quả đã công bố. Đã lưu bản notebook có chỉnh sửa cục bộ trước khi sắp xếp.
- Kiểm chứng: đã Restart Kernel → Run All bằng nbclient, 43/43 cell code chạy thành công. Đã so sánh mã các hàm tính toán, kiểm tra nội dung 16 tệp gốc bằng Git, xem hình và đối chiếu bảng. TVD trung bình 0,2427. VI và PI lần lượt chạy 840 và 7 vòng, cùng reward trung bình 344,32 và thành công 14/100 episode.
- Giới hạn: thời gian và bộ nhớ thay đổi theo lần đo. Báo cáo vẫn dùng số liệu tại 10b8da4. Chạy với một seed xây dựng mô hình và chế độ hiển thị khung cuối.

### Ngày 2026-12-30 — Kiểm chứng mô hình và so sánh policy

- Codex desktop (GPT-6) hỗ trợ bốn đợt cải thiện Lab01 theo `AGENTS.md`. Thành viên yêu cầu giữ thuật toán, cấu hình chính và kết quả đã công bố. Đã lưu bản gốc có chỉnh sửa cục bộ trước khi thực hiện. Chưa ghi nhận chỉnh sửa thủ công mới sau lần chạy này.
- AI bổ sung kiểm tra chuyển tiếp, MDP và nghiệm DP, tách ngân sách xây dựng và kiểm chứng, tái lập mốc 10 mẫu, trình bày luồng dữ liệu và biểu đồ, đối chiếu policy theo mã trạng thái và return theo seed. Đã cập nhật [báo cáo](labs/lab01/report_lab01.md) và README.
- Đã chạy toàn bộ [notebook](labs/lab01/lab01.ipynb) bằng nbclient từ kernel mới trong thư mục Lab01. Cả 52 cell mã chạy thành công. Đã xem 11 hình, kiểm tra 9 bảng CSV, đối chiếu các cột cũ ngoài thời gian và bộ nhớ, xác nhận 16 tệp tham chiếu giữ nguyên từng byte.
- Ba MDP nhỏ cho cùng ma trận chuyển, reward, giá trị, policy và lịch sử lặp với mã trước khi sửa. Các ca sai mã trạng thái, action, cờ kết thúc và reward NaN đều bị từ chối. Cả ba kiểm thử tiện ích chung đều đạt.
- TVD trung bình lần lượt là 0,3385 và 0,2427 với 10 và 30 mẫu mỗi cặp. VI chạy 840 vòng, PI chạy 7 vòng. Hai policy khác action tại 8 mã không gặp trong 100 episode đánh giá, cùng reward trung bình 344,32 và tỷ lệ thành công 14%.
- Phép so sánh dùng một seed xây dựng mô hình và dùng lại dải seed đánh giá 2026–2125. Chưa kiểm tra trên dải seed mới. Mô phỏng dùng chế độ hiển thị khung cuối. Thời gian và bộ nhớ phụ thuộc từng lần đo.

## Lab 02

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.

### Ngày 2026-12-29 — Chuẩn hóa workspace
- Công cụ/model: Codex desktop (GPT-6).
- AI hỗ trợ: tạo khung năm phần theo đề về Q-learning, SARSA và lịch giảm ε. Bổ sung kiểm tra môi trường FrozenLake-v1.
- Thành viên yêu cầu dùng chung bố cục giữa các lab. Chưa ghi nhận chỉnh sửa thủ công cho khung này.
- Kiểm chứng: đã Restart Kernel → Run All bằng nbclient, 2/2 cell code chạy thành công từ kernel mới. Đã đặt seed và kiểm tra observation cùng action space.
- Giới hạn: phần 3–5 mới có hướng dẫn, chưa có kết quả thực nghiệm.

## Lab 03

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.

### Ngày 2026-12-29 — Chuẩn hóa workspace
- Công cụ/model: Codex desktop (GPT-6).
- AI hỗ trợ: tạo khung năm phần theo đề về TD(0), Monte Carlo, n-step và mạng Q. Bổ sung kiểm tra môi trường CartPole-v1.
- Thành viên yêu cầu dùng chung bố cục giữa các lab. Chưa ghi nhận chỉnh sửa thủ công cho khung này.
- Kiểm chứng: đã Restart Kernel → Run All bằng nbclient, 2/2 cell code chạy thành công từ kernel mới. Đã đặt seed và kiểm tra observation cùng action space.
- Giới hạn: phần 3–5 mới có hướng dẫn, chưa có kết quả thực nghiệm.

## Lab 04

Chưa có bản ghi triển khai thuật toán. Thêm bản ghi theo mẫu khi thực hiện lab.

### Ngày 2026-12-29 — Chuẩn hóa workspace
- Công cụ/model: Codex desktop (GPT-6).
- AI hỗ trợ: tạo khung năm phần theo đề về DQN, bộ nhớ phát lại và mạng mục tiêu. Bổ sung kiểm tra môi trường CartPole-v1.
- Thành viên yêu cầu dùng chung bố cục giữa các lab. Chưa ghi nhận chỉnh sửa thủ công cho khung này.
- Kiểm chứng: đã Restart Kernel → Run All bằng nbclient, 2/2 cell code chạy thành công từ kernel mới. Đã đặt seed và kiểm tra observation cùng action space.
- Giới hạn: phần 3–5 mới có hướng dẫn, chưa có kết quả thực nghiệm.
