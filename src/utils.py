import os
import random
from pathlib import Path

import numpy as np


def set_seed(seed: int = 42) -> None:
    """Set random seeds for reproducibility."""
    random.seed(seed)
    np.random.seed(seed)
    os.environ["PYTHONHASHSEED"] = str(seed)
    try:
        import torch
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass


def prepare_output_dirs(lab_dir: Path) -> tuple[Path, Path]:
    """Create the current lab's figure and table directories."""
    figures = lab_dir / "outputs" / "figures"
    tables = lab_dir / "outputs" / "tables"
    for directory in (figures, tables):
        directory.mkdir(parents=True, exist_ok=True)
    return figures, tables
