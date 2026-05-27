import numpy as np


def simulate_population(sample, size: int = 10_000) -> np.ndarray:
    """產生用於視覺化的母體樣本。"""
    return sample(size)


def simulate_wlln(sample, true_mean: float, n: int):
    """模擬弱大數法則：樣本平均收斂與絕對誤差。"""
    x = sample(n)
    sample_mean = np.cumsum(x) / np.arange(1, n + 1)
    error = np.abs(sample_mean - true_mean)
    return sample_mean, error


def simulate_clt(sample, true_mean: float, true_var: float, n: int, repeat: int):
    """模擬中央極限定理：重複抽樣得到 Xbar 與標準化後的 Z。"""
    true_std = np.sqrt(true_var)

    means = np.array([
        sample(n).mean()
        for _ in range(repeat)
    ])

    z_values = (means - true_mean) / (true_std / np.sqrt(n))
    return means, z_values


def standard_normal_pdf(x: np.ndarray) -> np.ndarray:
    """標準常態分布密度函數。"""
    return 1 / np.sqrt(2 * np.pi) * np.exp(-0.5 * x**2)
