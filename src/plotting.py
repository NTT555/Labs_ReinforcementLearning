import os
import matplotlib.pyplot as plt
import numpy as np


def plot_rewards(rewards, window: int = 10, save_path: str = None, title: str = "Training Rewards"):
    """Plot episode rewards and moving average."""
    plt.figure(figsize=(10, 5))
    plt.plot(rewards, alpha=0.4, label="Episode Reward")
    if len(rewards) >= window:
        moving_avg = np.convolve(rewards, np.ones(window) / window, mode="valid")
        plt.plot(range(window - 1, len(rewards)), moving_avg, label=f"Moving Avg ({window})")
    plt.title(title)
    plt.xlabel("Episode")
    plt.ylabel("Reward")
    plt.legend()
    plt.grid(True, alpha=0.3)
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=150)
    plt.show()
