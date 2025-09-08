from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

def missing_summary(df: pd.DataFrame) -> pd.Series:
    """Return missing count per column (descending)."""
    return df.isna().sum().sort_values(ascending=False)

def savefig(path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=150, bbox_inches="tight")
