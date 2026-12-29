# Lab01

Báo cáo trả lời 22 câu hỏi của [đề Lab01](docs/Lab1.pdf), theo thứ tự trong đề. Số liệu tham chiếu lấy từ lần chạy tại `10b8da4`. Các mục được dẫn theo [notebook hiện tại](lab01.ipynb). Thời gian và bộ nhớ có thể thay đổi khi chạy lại. Mục 1 của đề là bước cài đặt thư viện.

## 2. Làm quen với CartPole và MountainCar

| Câu hỏi | CartPole-v1 | MountainCar-v0 |
|---|---|---|
| **1. Observation có bao nhiêu chiều?** | 4 chiều gồm vị trí xe, vận tốc xe, góc thanh và vận tốc góc. | 2 chiều gồm vị trí và vận tốc xe. |
| **2. State space thuộc loại nào?** | Liên tục trên cả bốn chiều. | Liên tục trên cả hai chiều. |
| **3. Action space thuộc loại nào?** | Rời rạc, gồm đẩy trái (0) và đẩy phải (1). | Rời rạc, gồm tăng tốc trái (0), không tác dụng lực (1) và tăng tốc phải (2). |
| **4. Reward được tính thế nào?** | +1 mỗi bước, kể cả bước thất bại. Tổng reward bằng số bước của episode. | −1 mỗi bước, kể cả bước đạt đích. Đến đích càng sớm thì tổng reward càng cao. |
| **5. Khi nào episode kết thúc?** | Thất bại khi vị trí xe vượt ±2,4 hoặc góc thanh vượt ±12°. Giới hạn thời gian là 500 bước. | Đạt đích khi vị trí ≥ 0,5 và vận tốc ≥ ngưỡng mục tiêu (mặc định 0). Giới hạn thời gian là 200 bước. |

Trong observation của MountainCar, vị trí nằm trong [−1,2; 0,6] và vận tốc trong [−0,07; 0,07]. Khi chọn action 1, xe vẫn có thể di chuyển do quán tính và trọng lực. Nếu episode dài $T$ bước, tổng reward không chiết khấu bằng $T$ trên CartPole và $-T$ trên MountainCar.

Trong cả hai môi trường, vòng lặp dừng khi Gymnasium trả về `terminated` hoặc `truncated`. Cờ đầu biểu thị điều kiện kết thúc của bài toán, cờ sau biểu thị việc chạm giới hạn thời gian trong lab. [Output khám phá môi trường](outputs/reference/notebook_output.txt)

## 3. Random Agent trên hai môi trường

**6. Reward trung bình là bao nhiêu?** Mục 4.1 chạy 120 episode cho mỗi môi trường, dùng seed 42. Trên CartPole, tổng reward trung bình là **22,6833**, độ lệch chuẩn **11,7438**, nhỏ nhất **8** và lớn nhất **73**. Trên MountainCar, cả 120 episode đều có tổng reward **−200**, do đó trung bình bằng **−200** và độ lệch chuẩn bằng **0**. [Thống kê từng môi trường](outputs/reference/notebook_output.txt)

**7. Reward có xu hướng tăng theo thời gian không?** Trên CartPole, reward dao động giữa các episode; kết quả tốt nhất xuất hiện ở episode 82. Đường trung bình trượt cũng lên xuống. Trên MountainCar, đường reward nằm ngang tại −200. Hai chuỗi này không cho thấy sự cải thiện bền vững trong lần chạy. [CartPole](outputs/reference/figures/random_agent_CartPole-v1.png) · [MountainCar](outputs/reference/figures/random_agent_MountainCar-v0.png)

**8. Random Agent có hội tụ không?** Policy đã cố định từ đầu: tại mỗi bước, agent lấy mẫu đều từ tập hành động. Vì không có bước cập nhật policy, agent không học dần tới một policy tối ưu. Trung bình reward qua nhiều episode có thể ổn định quanh kỳ vọng của policy cố định đó. MountainCar minh họa sự khác biệt này: reward ổn định ở −200 ngay cả khi xe dùng hết 200 bước. [Reward của MountainCar](outputs/reference/figures/random_agent_MountainCar-v0.png)

**9. Vì sao cần một policy học được?** Hành động phù hợp phụ thuộc vào trạng thái. Trong CartPole, hướng đẩy phải tính đến cả góc nghiêng và vận tốc góc. Trong MountainCar, xe cần chọn hướng tăng tốc phù hợp với chuyển động để tích lũy động năng. Một policy phụ thuộc trạng thái có thể phối hợp hành động qua nhiều bước. Phần đánh giá bên dưới kiểm tra lợi ích này trên CartPole.

## 4. MDP và Dynamic Programming cho CartPole

### Mô hình hóa và rời rạc hóa

Trạng thái của CartPole là bộ bốn biến ở câu 1. Tập hành động là {0, 1}. Khi áp dụng một hành động, động lực học của xe và thanh quyết định trạng thái tiếp theo. Mỗi bước nhận +1. Mô hình rời rạc gom các trường hợp thất bại vào một trạng thái hấp thụ có reward tương lai bằng 0. Notebook lập kế hoạch với hệ số chiết khấu 0,99 và đánh giá policy trong môi trường có giới hạn 500 bước.

**10. Vì sao CartPole không phải MDP hữu hạn?** Chỉ riêng góc thanh đã có thể nhận vô số giá trị trong một khoảng liên tục. Hai hành động rời rạc không làm cho tập trạng thái trở thành hữu hạn.

**11. Vì sao không thể áp dụng trực tiếp DP như trong bài?** Value Iteration và Policy Iteration dạng bảng cần liệt kê các trạng thái, lưu giá trị của từng trạng thái và tính kỳ vọng theo mô hình chuyển. Notebook chia mỗi chiều thành 10 bin, tạo 10.000 trạng thái thông thường và thêm một trạng thái hấp thụ. Nhờ đó, mỗi bộ chỉ số bin có thể ánh xạ tới một hàng của bảng giá trị. [Các khoảng rời rạc hóa](outputs/reference/tables/state_bounds.csv)

**12. Nếu tăng số bin thì điều gì xảy ra?** Các ô nhỏ hơn giúp phân biệt những trạng thái có góc hoặc vận tốc gần nhau. Nếu mỗi chiều có cùng số bin là b, số trạng thái thông thường bằng b⁴. Theo công thức này, tăng gấp đôi số bin trên cả bốn chiều làm số trạng thái và số cặp trạng thái–hành động tăng 16 lần.

**13. Đánh đổi giữa độ chính xác và chi phí tính toán thế nào?** Bin nhỏ có thể giảm sai số do gộp trạng thái. Tuy nhiên, với ngân sách lấy mẫu cố định, mỗi cặp có ít quan sát hơn và xác suất ước lượng có thể dao động mạnh hơn. Giữ nguyên số mẫu mỗi cặp lại làm tăng chi phí thu mẫu, lưu ma trận và cập nhật giá trị. Lab đã chạy cấu hình 10 bin mỗi chiều; ảnh hưởng của các cấu hình bin khác ở đây là phân tích lý thuyết.

### Ước lượng và kiểm chứng mô hình

**14. Cần bao nhiêu mẫu để ước lượng tốt?** Lab lấy **30 mẫu cho mỗi cặp**, tổng cộng **600.000 transitions** ở seed 42. Mọi cặp đều được lấy mẫu, nhưng một chuyển tiếp hiếm vẫn có thể chưa xuất hiện. Với cùng 10 bin mỗi chiều và cùng tập kiểm chứng, tăng từ 10 lên 30 mẫu/cặp làm TVD trung bình giảm từ 0,3385 xuống 0,2427. Kết quả dùng một seed xây dựng mô hình và chưa xác định số mẫu tối thiểu. [Mốc 10 mẫu/cặp](https://github.com/NTT555/Labs_ReinforcementLearning/blob/f4a4c90/labs/lab01/outputs/notebook_output.txt) [Số mẫu và độ bao phủ](outputs/reference/notebook_output.txt)

**15. Mô hình ước lượng có chính xác không?** Mục 4.3 giữ nguyên mô hình và lấy thêm **30 mẫu mỗi cặp** ở seed 43, tổng cộng **600.000 transitions**. Trạng thái ban đầu được lấy đều trong cùng các bin. TVD bằng một nửa tổng chênh lệch tuyệt đối giữa hai phân phối trạng thái kế tiếp. TVD trung bình là **0,2427** cho action 0, **0,2426** cho action 1 và **0,2427** trên tất cả các cặp. Phân vị 90% là **0,3667**. Hai phân phối thực nghiệm còn chênh lệch; TVD này chịu sai số lấy mẫu của cả hai tập. Phép kiểm chứng đo xác suất chuyển trạng thái dưới cách lấy mẫu của lab, không đo sai số tổng reward của policy. [Output kiểm chứng](outputs/reference/notebook_output.txt)

### Hội tụ, tài nguyên và hiệu suất policy

| Thuật toán | Số vòng lặp | Thời gian (s) | Bộ nhớ đỉnh do tracemalloc ghi nhận (MiB) |
|---|---:|---:|---:|
| Value Iteration (VI) | 840 | 0,3881 | 0,7023 |
| Policy Iteration (PI) | 7 | 5,2211 | 3,5352 |

**16. Phương pháp nào hội tụ nhanh hơn?** PI ổn định policy sau **7 vòng**. VI cần **840 vòng** để chênh lệch cập nhật giá trị nhỏ hơn ngưỡng 10⁻⁶, nhưng hoàn tất nhanh hơn theo thời gian thực. Một vòng PI bao gồm giải hệ phương trình đánh giá policy, còn một vòng VI thực hiện cập nhật Bellman. Hai số vòng lặp vì vậy đại diện cho hai lượng công việc khác nhau. [Bảng đo](outputs/reference/tables/dp_comparison.csv) · [Đồ thị hội tụ](outputs/reference/figures/dp_convergence.png)

**17. Phương pháp nào tốn tài nguyên hơn?** Trong lần đo trên cùng mô hình, PI dùng nhiều thời gian hơn và có mức cấp phát đỉnh được theo dõi cao hơn VI. Thời gian và bộ nhớ được đo ở các lần gọi riêng. Mô hình đã được tạo trước lúc đo bộ nhớ; tracemalloc có thể bỏ sót một số cấp phát nội bộ của SciPy. Các giá trị trong bảng không đại diện cho tổng RAM của tiến trình. [Bảng đo thời gian và bộ nhớ](outputs/reference/tables/dp_comparison.csv)

**So sánh với Random Agent.** Mục 5.3 đánh giá ba policy trên cùng 100 seed khởi tạo CartPole, từ 2026 đến 2125. Đây là tập đánh giá riêng với 120 episode ở mục 4.1.

| Policy | Reward trung bình | Độ lệch chuẩn | Min–max | Tỷ lệ đạt giới hạn 500 bước mà không thất bại |
|---|---:|---:|---:|---:|
| Random | 23,33 | 11,31 | 8–58 | 0% |
| VI | 344,32 | 93,30 | 187–500 | 14% |
| PI | 344,32 | 93,30 | 187–500 | 14% |

Hai policy DP có cùng các thống kê tổng hợp trong lần đánh giá. Trên đồ thị trung bình trượt 10 episode, hai đường reward của VI và PI chồng lên nhau. Cả hai giữ thanh thăng bằng lâu hơn Random về trung bình, nhưng reward dao động đáng kể giữa các trạng thái đầu và chỉ 14% episode đạt tiêu chí thành công. Random có độ lệch chuẩn tuyệt đối nhỏ hơn đồng thời kết thúc sớm hơn. Tốc độ hội tụ chỉ áp dụng cho giai đoạn lập kế hoạch của VI và PI; cả ba policy đều cố định trong 100 episode đánh giá. [Bảng đánh giá](outputs/reference/tables/lab01_comparison.csv) · [Reward theo episode](outputs/reference/figures/policy_reward_curve.png)

## 5. Phân tích bản chất thuật toán

**18. DP có cần mô hình môi trường không?** Có, đối với các cập nhật Bellman trong bài. Để tính giá trị của hành động tại một trạng thái, thuật toán cần reward kỳ vọng và phân phối trạng thái kế tiếp. Trong lab, hai thành phần này là bảng R và các ma trận P theo từng action.

**19. Vì sao phải ước lượng xác suất chuyển trước khi áp dụng DP?** Notebook có thể gọi simulator để quan sát một bước, còn thuật toán dạng bảng cần cả phân phối trên các ô kế tiếp. Hai trạng thái liên tục trong cùng bin có thể đi vào hai bin khác nhau dưới cùng action. Tần suất các kết quả đó cung cấp trọng số để tính kỳ vọng trong phương trình Bellman. Nếu biết chính xác mô hình rời rạc thì có thể dùng trực tiếp các xác suất đã biết.

**20. DP còn khả thi với 100.000 trạng thái không?** Có thể, tùy số chuyển tiếp khác 0 và cách lưu trữ. Với hai action, ma trận dày cần tới 2 × (100.000)² phần tử chỉ cho xác suất chuyển. Ma trận thưa tiết kiệm đáng kể nếu mỗi cặp chỉ dẫn đến một số ít trạng thái. Chi phí còn phụ thuộc số vòng cập nhật và chi phí giải hệ của PI. Thí nghiệm này chạy với 10.001 trạng thái kể cả trạng thái hấp thụ; chưa có thời gian hay mức RAM thực đo cho 100.000 trạng thái.

**21. Vì sao DP khó áp dụng trực tiếp cho môi trường liên tục?** Ngoài việc không thể lưu một hàng cho từng trạng thái, phép tính kỳ vọng có thể đòi hỏi tích phân trên các trạng thái kế tiếp. Rời rạc hóa chuyển bài toán về dạng bảng, nhưng số ô tăng nhanh theo số chiều và kết quả phụ thuộc cách chia bin.

**22. Ưu điểm và nhược điểm lớn nhất của model-based DP là gì?** Ưu điểm là tái sử dụng cùng mô hình để đánh giá nhiều hành động và cải thiện policy mà không cần gọi lại môi trường ở mỗi vòng lập kế hoạch. Nhược điểm là chất lượng policy phụ thuộc vào mô hình và độ phân giải của state space. Trong Lab01, cả VI và PI đã hội tụ trên mô hình ước lượng, trong khi TVD kiểm chứng vẫn bằng 0,2427 và tỷ lệ thành công trên CartPole là 14%. Các phép đo này cho thấy hội tụ của DP và hiệu suất trong môi trường gốc là hai tiêu chí cần đánh giá riêng. [TVD kiểm chứng](outputs/reference/notebook_output.txt) · [Kết quả đánh giá policy](outputs/reference/tables/lab01_comparison.csv)
