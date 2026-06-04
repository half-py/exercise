# simulation.py

import numpy as np
from scipy.stats import kstest


def ks_test_standard_normal(z_values):
    """
    對標準化後的 Z 做 KS 檢定。

    H0：Z 來自標準常態分布 N(0,1)
    """
    ks_stat, p_value = kstest(z_values, "norm")

    return ks_stat, p_value

def simulate_population(
    sample,
    size: int = 10_000
) -> np.ndarray:
    """
    產生母體資料。

    用途：
    -----
    用來畫出：
    - 母體分布圖
    - 原始資料 histogram

    參數：
    -----
    sample:
        抽樣函式

    size:
        母體大小
    """

    return sample(size)


def simulate_wlln(
    sample,
    true_mean: float,
    n: int
):
    """
    模擬弱大數法則 Weak Law of Large Numbers。

    核心概念：
    --------
    當樣本數 n 越來越大時：

        X̄_n → μ

    樣本平均會逐漸接近母體平均。

    回傳：
    -----
    sample_mean:
        每一步的樣本平均

    error:
        與真實平均數的誤差
    """

    # 抽 n 筆資料
    x = sample(n)

    # np.cumsum:
    # 累積加總

    # np.arange(1, n+1):
    # [1,2,3,...,n]

    # 因此：
    # cumulative sum / 資料數量
    # 就會得到每一步的樣本平均
    sample_mean = (
        np.cumsum(x)
        / np.arange(1, n + 1)
    )

    # 計算絕對誤差
    error = np.abs(sample_mean - true_mean)

    return sample_mean, error


def simulate_clt(
    sample,
    true_mean: float,
    true_var: float,
    n: int,
    repeat: int
):
    """
    模擬中央極限定理 CLT。

    CLT:
    ----
    當 n 足夠大：

        (X̄ - μ) / (σ / sqrt(n))

    會近似：

        N(0,1)

    這裡會：
    --------
    1. 重複抽樣
    2. 計算每次的 X̄
    3. 做標準化得到 Z

    回傳：
    -----
    means:
        每次抽樣得到的樣本平均

    z_values:
        標準化後的值
    """

    # 母體標準差 σ
    true_std = np.sqrt(true_var)

    # 重複 repeat 次抽樣
    means = np.array([

        # 每次抽 n 個樣本後取平均
        sample(n).mean()

        for _ in range(repeat)
    ])

    # CLT 標準化公式
    z_values = (
        (means - true_mean)
        / (true_std / np.sqrt(n))
    )

    return means, z_values


def standard_normal_pdf(
    x: np.ndarray
) -> np.ndarray:
    """
    標準常態分布密度函數。

    數學公式：
    --------

              1
    ------------------- exp(-x²/2)
       sqrt(2π)

    用途：
    -----
    在 CLT 圖上疊加理論 N(0,1) 曲線。
    """

    return (
        1 / np.sqrt(2 * np.pi)
        * np.exp(-0.5 * x**2)
    )


def standard_normal_cdf(
    x: np.ndarray
) -> np.ndarray:
    """
    標準常態分布累積分布函數 CDF。

    用途：
    -----
    在 KS 檢定圖中畫出理論分布：

        F_0(x) = P(Z <= x), Z ~ N(0,1)
    """

    from scipy.stats import norm

    return norm.cdf(x)
