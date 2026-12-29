from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


def plot_rewards(
    rewards,
    window: int = 10,
    save_path: str | Path | None = None,
    title: str = "Training Rewards",
    *,
    first_episode: int = 0,
    show_stats: bool = False,
):
    """Plot returns and their trailing mean, aligned to the last episode in each window."""
    if window < 1:
        raise ValueError("window must be positive")

    episodes = np.arange(len(rewards)) + first_episode
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(episodes, rewards, alpha=0.4, label="Episode Reward")
    if len(rewards) >= window:
        moving_avg = np.convolve(rewards, np.ones(window) / window, mode="valid")
        ax.plot(episodes[window - 1:], moving_avg, label=f"Moving Avg ({window})")
    if show_stats and len(rewards):
        for name, value, color in (
            ("Mean", np.mean(rewards), "seagreen"),
            ("Max", np.max(rewards), "tab:purple"),
            ("Min", np.min(rewards), "tab:red"),
        ):
            ax.axhline(value, color=color, linestyle="--", label=f"{name} Reward: {value:.2f}")
    ax.set(title=title, xlabel="Episode", ylabel="Reward")
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(save_path, bbox_inches="tight", dpi=150)
    plt.show()
