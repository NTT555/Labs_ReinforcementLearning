# Lab04

[Đề Lab04](docs/Lab4.pdf) · [Notebook](lab04.ipynb)

Trạng thái: chưa có kết quả thực nghiệm.

## 4.1. Xấp xỉ hàm Q bằng mạng nơ-ron

1. Vì sao Q-table không dùng được cho state liên tục?
2. Function approximation trong RL là gì?
3. Vì sao output layer = số action?
4. Vai trò của ReLU là gì?
5. Neural network giúp generalize như thế nào?

## 4.2. DQN cơ bản

1. Vì sao target dùng max Q(s’, a)?
2. Bootstrapping trong DQN là gì?
3. Nếu target thay đổi liên tục → điều gì xảy ra?
4. So sánh với Q-learning (tabular)

## 4.3. Experience Replay

1. Vì sao không train trực tiếp từng bước?
2. Correlation trong RL là gì?
3. Replay buffer giúp gì cho convergence?
4. Buffer size ảnh hưởng thế nào?

## 4.4. Target Network

1. Vì sao target network giúp ổn định?
2. Nếu không dùng target network thì sao?
3. Update quá thường xuyên → ảnh hưởng gì?

## 4.5. Đánh giá và phân tích

1. Khi nào model học tốt (loss)?
2. Khi nào agent đạt policy tốt (reward)?
3. Vì sao Deep RL khó ổn định hơn tabular RL?
4. Overestimation bias là gì?
