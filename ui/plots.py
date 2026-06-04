import numpy as np

from core.simulation import standard_normal_pdf, standard_normal_cdf
from ui.plot_style import create_figure, style_ax


def plot_population(x, true_mean: float):
    fig, ax = create_figure()

    ax.hist(
        x,
        bins=60,
        density=True,
        alpha=0.85,
        color="#60A5FA",
        edgecolor="#0E1117",
        label="母體樣本",
    )

    ax.axvline(
        true_mean,
        linestyle="--",
        linewidth=2.2,
        color="#FACC15",
        label="母體平均 $\\mu$",
    )

    ax.set_title("母體分布：原始資料長什麼樣子", fontsize=16, pad=15)
    ax.set_xlabel("X", fontsize=12)
    ax.set_ylabel("密度", fontsize=12)

    style_ax(ax)
    return fig


def plot_wlln_mean(sample_mean, true_mean: float):
    fig, ax = create_figure()

    ax.plot(
        sample_mean,
        linewidth=1.8,
        color="#A78BFA",
        label="樣本平均 $\\bar X_n$",
    )

    ax.axhline(
        true_mean,
        linestyle="--",
        linewidth=2.2,
        color="#FACC15",
        label="母體平均 $\\mu$",
    )

    ax.set_title("弱大數法則：樣本平均逐漸靠近母體平均", fontsize=16, pad=15)
    ax.set_xlabel("樣本數 n", fontsize=12)
    ax.set_ylabel("樣本平均", fontsize=12)

    style_ax(ax)
    return fig


def plot_wlln_error(error):
    fig, ax = create_figure()

    ax.plot(
        error,
        linewidth=1.8,
        color="#34D399",
        label="$|\\bar X_n - \\mu|$",
    )

    ax.set_title("誤差變化：樣本平均與母體平均的距離", fontsize=16, pad=15)
    ax.set_xlabel("樣本數 n", fontsize=12)
    ax.set_ylabel("絕對誤差", fontsize=12)

    style_ax(ax)
    return fig


def plot_sample_means(means, true_mean: float):
    fig, ax = create_figure()

    ax.hist(
        means,
        bins=50,
        density=True,
        alpha=0.85,
        color="#38BDF8",
        edgecolor="#0E1117",
        label="樣本平均 $\\bar X$",
    )

    ax.axvline(
        true_mean,
        linestyle="--",
        linewidth=2.2,
        color="#FACC15",
        label="母體平均 $\\mu$",
    )

    ax.set_title("未標準化：重複抽樣得到的樣本平均分布", fontsize=16, pad=15)
    ax.set_xlabel("樣本平均 $\\bar X$", fontsize=12)
    ax.set_ylabel("密度", fontsize=12)

    style_ax(ax)
    return fig


def plot_standardized_z(z_values):
    fig, ax = create_figure()

    ax.hist(
        z_values,
        bins=50,
        density=True,
        alpha=0.85,
        color="#34D399",
        edgecolor="#0E1117",
        label="標準化後的樣本平均 Z",
    )

    x = np.linspace(-4, 4, 400)
    ax.plot(
        x,
        standard_normal_pdf(x),
        linewidth=2.5,
        color="#F472B6",
        label="標準常態 $N(0,1)$",
    )

    ax.axvline(
        0,
        linestyle="--",
        linewidth=2.2,
        color="#FACC15",
        label="平均數 0",
    )

    ax.set_title("標準化後：接近標準常態 N(0,1)", fontsize=16, pad=15)
    ax.set_xlabel("Z 值", fontsize=12)
    ax.set_ylabel("密度", fontsize=12)

    style_ax(ax)
    return fig



def plot_ecdf_vs_standard_normal_cdf(z_values):
    """
    畫出經驗分布函數 ECDF 與理論標準常態 CDF。

    這張圖對應 KS 檢定統計量：

        D_n = sup_x |F_n(x) - F_0(x)|

    其中最大垂直距離就是 KS Statistic。
    """

    fig, ax = create_figure()

    # 由小到大排序，準備畫 ECDF
    z_sorted = np.sort(z_values)

    # ECDF：第 i 個排序後樣本，其累積比例為 i / n
    ecdf = np.arange(1, len(z_sorted) + 1) / len(z_sorted)

    # 理論標準常態 CDF
    x = np.linspace(
        min(-4, z_sorted.min()),
        max(4, z_sorted.max()),
        600,
    )
    theoretical_cdf = standard_normal_cdf(x)

    ax.step(
        z_sorted,
        ecdf,
        where="post",
        linewidth=2.2,
        color="#38BDF8",
        label="經驗 CDF：$F_n(x)$",
    )

    ax.plot(
        x,
        theoretical_cdf,
        linewidth=2.5,
        color="#F472B6",
        label="標準常態 CDF：$F_0(x)$",
    )

    # 找出樣本點上 ECDF 與理論 CDF 的最大差距位置
    theoretical_at_sample = standard_normal_cdf(z_sorted)
    diff = np.abs(ecdf - theoretical_at_sample)
    max_index = np.argmax(diff)
    x_star = z_sorted[max_index]

    ax.vlines(
        x_star,
        theoretical_at_sample[max_index],
        ecdf[max_index],
        linewidth=2.8,
        color="#FACC15",
        label="最大垂直距離：KS Statistic",
    )

    ax.set_title("KS 檢定視覺化：經驗 CDF vs 理論 CDF", fontsize=16, pad=15)
    ax.set_xlabel("Z 值", fontsize=12)
    ax.set_ylabel("累積機率", fontsize=12)
    ax.set_ylim(-0.02, 1.02)

    style_ax(ax)
    return fig
