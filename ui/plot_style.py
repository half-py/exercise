import matplotlib
import matplotlib.pyplot as plt


# =========================
# 中文字體設定
# =========================
matplotlib.rcParams["font.family"] = [
    "Microsoft JhengHei",
    "Noto Sans CJK TC",
    "PingFang TC",
    "SimHei",
]
matplotlib.rcParams["axes.unicode_minus"] = False


def create_figure(figsize=(11, 5.5)):
    fig, ax = plt.subplots(figsize=figsize)
    return fig, ax


def style_ax(ax, show_legend: bool = True) -> None:
    """統一 Matplotlib 深色圖表風格。"""

    ax.set_facecolor("#1E1E2E")
    ax.figure.set_facecolor("#0E1117")

    ax.grid(color="white", alpha=0.12)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#CCCCCC")
    ax.spines["bottom"].set_color("#CCCCCC")

    ax.tick_params(colors="#F5F5F5")
    ax.xaxis.label.set_color("#F5F5F5")
    ax.yaxis.label.set_color("#F5F5F5")
    ax.title.set_color("#F5F5F5")

    if show_legend:
        legend = ax.legend(frameon=True)
        if legend is not None:
            legend.get_frame().set_facecolor("#1E1E2E")
            legend.get_frame().set_edgecolor("#444444")

            for text in legend.get_texts():
                text.set_color("#F5F5F5")
