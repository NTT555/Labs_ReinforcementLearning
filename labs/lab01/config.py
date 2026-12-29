"""Cấu hình thực nghiệm của Lab01."""

CARTPOLE = "CartPole-v1"
MOUNTAINCAR = "MountainCar-v0"
RANDOM_EPISODES = 120

SEED = 42
VALIDATION_SEED = SEED + 1
N_BINS = (10, 10, 10, 10)
N_SAMPLES = 30  # Số mẫu cho mỗi cặp trạng thái và hành động
GAMMA = 0.99

TEST_SEED = 2026
TEST_EPISODES = 100
RENDER_DELAY = 0.02  # Giây giữa hai khung hình, đặt 0 để chỉ xem khung cuối
