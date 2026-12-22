# Lab03

[Đề Lab03](docs/Lab3.pdf) · [Notebook](lab03.ipynb)

Trạng thái: chưa có kết quả thực nghiệm.

## 3.1. Temporal Difference Learning

1. Bootstrapping trong TD Learning là gì? Vì sao TD không cần đợi đến cuối episode?
2. So sánh cách cập nhật của TD(0) với Monte Carlo Prediction.
3. TD(0) có bias và variance như thế nào so với Monte Carlo?
4. Vì sao TD Learning phù hợp với môi trường online hơn Monte Carlo?
5. Giải thích ý nghĩa từng thành phần trong công thức cập nhật TD(0).
6. Nếu learning rate quá lớn hoặc quá nhỏ thì ảnh hưởng gì đến hội tụ?
7. Khi gamma tiến gần 1, giá trị trạng thái thay đổi như thế nào?
8. Cài đặt bảng giá trị V(s) cho môi trường CartPole như thế nào khi state là continuous?
9. Viết hàm update TD(0) và giải thích từng dòng code.
10. Làm thế nào để discretize state trong CartPole?
11. So sánh TD(0) với Monte Carlo theo: tốc độ hội tụ, độ ổn định
12. Khi số episode tăng, sai số giữa V(s) và giá trị thực thay đổi ra sao?
13. Vẽ learning curve và giải thích xu hướng
14. TD(0) có thể áp dụng trực tiếp cho action-value không?
15. Nếu reward rất thưa (sparse), TD(0) gặp vấn đề gì?

## 3.2. n-step Q-learning

1. Ý tưởng chính của n-step learning là gì?
2. n-step return khác gì so với return của TD(0) và Monte Carlo?
3. Khi n tăng, bias và variance thay đổi như thế nào?
4. Giải thích công thức n-step return trong Q-learning.
5. Vai trò của max Q trong cập nhật là gì?
6. Tại sao n-step giúp lan truyền reward nhanh hơn TD(0)?
7. Thiết kế cấu trúc n-step buffer gồm những thành phần nào?
8. Làm thế nào để xử lý khi episode kết thúc trước khi đủ n bước?
9. Viết hàm tính n-step return từ buffer
10. So sánh với các giá trị n = 1, 3, 5: tốc độ học, độ ổn định
11. Khi n quá lớn, điều gì xảy ra?
12. So sánh n-step Q-learning với TD(0)
13. Khi nào nên chọn n nhỏ? Khi nào nên chọn n lớn?
14. n-step có phù hợp với môi trường dài episode không?

## 3.3. Xấp xỉ hàm Q bằng mạng nơ-ron

1. Vì sao Q-table không phù hợp với state liên tục?
2. Ý tưởng của function approximation là gì?
3. Sự khác biệt giữa Q-table và Q-network
4. Giải thích kiến trúc mạng neural dùng để xấp xỉ Q(s, a)
5. Vì sao output layer có số node bằng số action?
6. Vai trò của hàm ReLU trong mạng
7. Giải thích hàm loss trong Q-learning với neural network
8. Vì sao target có dạng max Q(s’, a)?
9. Điều gì xảy ra nếu target thay đổi quá nhanh? So sánh Q-network với Q-table về: khả năng tổng quát hóa, tốc độ học.
10. Quan sát đồ thị loss: khi nào model học tốt?
11. Quan sát reward: khi nào agent đạt policy tốt?
