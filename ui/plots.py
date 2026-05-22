import matplotlib.pyplot as plt
import numpy as np


def setup_chinese_font():
    """
    設定 matplotlib 中文字體。
    """

    plt.rcParams["font.sans-serif"] = [
        "Microsoft JhengHei",
        "PingFang TC",
        "Noto Sans CJK TC"
    ]

    plt.rcParams["axes.unicode_minus"] = False


def plot_chebyshev(data, mu, C, title, xlabel):
    """
    畫出柴比雪夫不等式示意圖。

    data  : 要畫的資料，例如 X 或 X_bar
    mu    : 母體平均數
    C     : 距離平均數的界線，現在 C = kσ
    title : 圖表標題
    xlabel: x 軸名稱
    """

    fig, ax = plt.subplots(figsize=(9, 5))

    ax.hist(
        data,
        bins=60,
        density=True,
        alpha=0.65,
        edgecolor="white"
    )

    ax.axvspan(
        mu - C,
        mu + C,
        alpha=0.15,
        color="orange",
        label="區間 [μ - kσ, μ + kσ]"
    )

    ax.axvline(
        mu,
        color="black",
        linestyle="--",
        linewidth=2.5,
        label="平均數 μ"
    )

    ax.axvline(
        mu - C,
        color="red",
        linestyle="--",
        linewidth=2.5,
        label="下界 μ - kσ"
    )

    ax.axvline(
        mu + C,
        color="green",
        linestyle="--",
        linewidth=2.5,
        label="上界 μ + kσ"
    )

    ax.set_title(title, fontsize=14)
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel("密度", fontsize=12)

    ax.grid(alpha=0.25)
    ax.legend()

    fig.tight_layout()

    return fig


def plot_distribution_comparison(results):
    """
    畫出不同分布的外側比例與柴比雪夫上界比較圖。
    """

    names = [item["distribution"] for item in results]
    outside_ratios = [item["outside_ratio"] for item in results]
    bounds = [item["chebyshev_bound"] for item in results]

    x = np.arange(len(names))
    width = 0.35

    fig, ax = plt.subplots(figsize=(11, 5))

    ax.bar(
        x - width / 2,
        outside_ratios,
        width,
        label="實際外側比例"
    )

    ax.bar(
        x + width / 2,
        bounds,
        width,
        label="柴比雪夫上界"
    )

    ax.set_title("不同分布下的柴比雪夫不等式比較", fontsize=14)
    ax.set_ylabel("比例")
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=20)

    ax.grid(axis="y", alpha=0.25)
    ax.legend()

    fig.tight_layout()

    return fig