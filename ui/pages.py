import streamlit as st

from core.distributions import (
    generate_distribution_samples,
    compute_chebyshev_comparison
)

from ui.plots import (
    plot_chebyshev,
    plot_distribution_comparison
)


def show_formula_overview_page():
    """
    顯示公式總覽頁。

    這一頁負責說明兩個版本的差異：
    1. 單一隨機變數 X
    2. 樣本平均數 X_bar
    """

    st.markdown("## 公式總覽")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)

        st.markdown(
            '<div class="formula-title">版本一：單一隨機變數 X</div>',
            unsafe_allow_html=True
        )

        st.latex(r"P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}")

        st.write(
            "這裡觀察的是單一觀測值 X 是否落在平均數 μ 的 k 個標準差之外。"
        )

        st.write(
            "即使抽樣數 N 很大，單一 X 本身通常不會收斂到 μ。"
        )

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)

        st.markdown(
            '<div class="formula-title">版本二：樣本平均數 X_bar</div>',
            unsafe_allow_html=True
        )

        st.latex(r"P(|\bar X-\mu|\ge k\sigma)\le \frac{1}{nk^2}")

        st.write(
            "這裡觀察的是樣本平均數 X_bar 是否落在平均數 μ 的 k 個母體標準差之外。"
        )

        st.write(
            "因為 Var(X_bar)=σ²/n，所以右邊會多一個 n。"
        )

        st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("### 核心差別")

    st.latex(r"X \text{ 是單一觀測值}")

    st.latex(
        r"\bar X = \frac{1}{n}\sum_{i=1}^{n}X_i"
        r"\text{ 是 } n \text{ 個觀測值的平均}"
    )

    st.markdown("### 門檻設定")

    st.latex(r"C=k\sigma")

    st.write(
        "因此圖上的上下界其實仍然是 μ − C 與 μ + C，"
        "只是現在 C 不是手動輸入，而是由 kσ 決定。"
    )


def show_single_variable_page(mu, sigma, k, C, X, outside_ratio_X, bound_X):
    """
    顯示單一隨機變數 X 的結果頁。

    左側顯示公式與數值結果，
    右側顯示直方圖。
    """

    st.markdown("## 版本一：單一隨機變數 X")

    left, right = st.columns([0.9, 1.4])

    with left:
        st.markdown("### 不等式")

        st.latex(r"P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}")

        st.markdown("### 目前設定")

        st.latex(rf"\mu={mu},\quad \sigma={sigma},\quad k={k}")

        st.latex(rf"C=k\sigma={C:.4f}")

        st.metric(
            label="實際比例 P(|X - μ| ≥ kσ)",
            value=f"{outside_ratio_X:.4f}"
        )

        st.metric(
            label="柴比雪夫上界 1 / k²",
            value=f"{bound_X:.4f}"
        )

        st.info(
            "這裡觀察的是單一觀測值 X 是否落在平均數 μ 的 k 個標準差之外。"
            "N 變大時，穩定的是外側比例，不是單一 X 本身。"
        )

    with right:
        fig = plot_chebyshev(
            data=X,
            mu=mu,
            C=C,
            title="單一隨機變數 X：k 個標準差版本",
            xlabel="X 的取值"
        )

        st.pyplot(fig)


def show_sample_mean_page(
    mu,
    sigma,
    k,
    C,
    n,
    X_bar,
    outside_ratio_Xbar,
    bound_Xbar,
    var_xbar
):
    """
    顯示樣本平均數 X_bar 的結果頁。

    左側顯示公式與數值結果，
    右側顯示樣本平均數的分布圖。
    """

    st.markdown("## 版本二：樣本平均數 X_bar")

    left, right = st.columns([0.9, 1.4])

    with left:
        st.markdown("### 不等式")

        st.latex(r"P(|\bar X-\mu|\ge k\sigma)\le \frac{1}{nk^2}")

        st.markdown("### 目前設定")

        st.latex(rf"\mu={mu},\quad \sigma={sigma},\quad n={n},\quad k={k}")

        st.latex(rf"C=k\sigma={C:.4f}")

        st.latex(
            rf"\operatorname{{Var}}(\bar X)"
            rf"=\frac{{\sigma^2}}{{n}}={var_xbar:.4f}"
        )

        st.metric(
            label="實際比例 P(|X_bar - μ| ≥ kσ)",
            value=f"{outside_ratio_Xbar:.4f}"
        )

        st.metric(
            label="柴比雪夫上界 1 / (nk²)",
            value=f"{bound_Xbar:.4f}"
        )

        st.success(
            "這裡的門檻是 k 個母體標準差 σ。"
            "因為 X_bar 的變異數是 σ²/n，所以理論上界會變成 1/(nk²)。"
        )

    with right:
        fig = plot_chebyshev(
            data=X_bar,
            mu=mu,
            C=C,
            title=r"樣本平均數 $\bar{X}$：k 個標準差版本",
            xlabel=r"樣本平均數 $\bar{X}$"
        )

        st.pyplot(fig)


def show_distribution_free_page(mu, sigma, k, N, seed):
    """
    顯示不限分布的柴比雪夫不等式模擬頁。

    這一頁用多種不同分布說明：
        柴比雪夫不等式不需要常態分布假設。
    """

    st.markdown("## 不限分布模擬")

    st.write(
        "這一頁用不同形狀的分布來示範：柴比雪夫不等式不是常態分布專用。"
    )

    st.latex(r"P(|X-\mu|\ge k\sigma)\le \frac{1}{k^2}")

    st.info(
        "只要隨機變數具有有限平均數與有限變異數，"
        "柴比雪夫不等式就可以使用。"
    )

    # 產生不同分布
    samples = generate_distribution_samples(
        mu=mu,
        sigma=sigma,
        N=N,
        seed=seed
    )

    # 計算各分布的外側比例與理論上界
    results = compute_chebyshev_comparison(
        samples=samples,
        mu=mu,
        sigma=sigma,
        k=k
    )

    left, right = st.columns([0.9, 1.4])

    with left:
        st.markdown("### 目前設定")

        st.latex(rf"\mu={mu},\quad \sigma={sigma},\quad k={k}")

        st.latex(rf"C=k\sigma={k * sigma:.4f}")

        st.metric(
            label="柴比雪夫上界 1 / k²",
            value=f"{min(1 / k**2, 1):.4f}"
        )

        st.markdown("### 分布說明")

        st.write("本頁比較以下分布：")

        st.markdown(
            """
            - Normal：對稱鐘形分布
            - Uniform：平坦分布
            - Exponential：右偏分布
            - Gamma：右偏但較平滑
            - Student-t df=3：厚尾分布
            - Mixture Normal：雙峰分布
            """
        )

    with right:
        fig = plot_distribution_comparison(results)
        st.pyplot(fig)

    st.markdown("---")

    st.markdown("## 查看單一分布的形狀")

    selected_distribution = st.selectbox(
        "選擇要查看的分布",
        list(samples.keys())
    )

    selected_data = samples[selected_distribution]

    fig = plot_chebyshev(
        data=selected_data,
        mu=mu,
        C=k * sigma,
        title=f"{selected_distribution} 分布：柴比雪夫不等式示意圖",
        xlabel="X 的取值"
    )

    st.pyplot(fig)

    st.markdown("### 數值比較表")

    table_data = []

    for item in results:
        table_data.append({
            "分布": item["distribution"],
            "實際外側比例": round(item["outside_ratio"], 4),
            "柴比雪夫上界": round(item["chebyshev_bound"], 4),
            "是否小於上界": item["outside_ratio"] <= item["chebyshev_bound"]
        })

    st.dataframe(table_data, use_container_width=True)

    st.success(
        "你可以看到不同分布的形狀差異很大，但實際外側比例仍然不會超過柴比雪夫上界。"
    )


def show_convergence_page():
    """
    顯示收斂觀察頁。

    用來說明：
    1. 單一觀測值 X 不會收斂到 μ
    2. 樣本平均數 X_bar 會收斂到 μ
    """

    st.markdown("## 收斂觀察")

    st.markdown("### 1. 單一觀測值 X 不會收斂到 μ")

    st.write(
        "即使抽很多次，每一個新的觀測值仍然來自同一個分布。"
    )

    st.latex(r"X_1, X_2, X_3,\dots \not\to \mu")

    st.write("真正會穩定的是外側比例：")

    st.latex(
        r"\frac{1}{N}\sum_{i=1}^{N} I(|X_i-\mu|\ge k\sigma)"
        r"\to P(|X-\mu|\ge k\sigma)"
    )

    st.markdown("---")

    st.markdown("### 2. 樣本平均數 X_bar 會收斂到 μ")

    st.write(
        "因為樣本平均數的變異數會隨著 n 增加而下降。"
    )

    st.latex(r"\operatorname{Var}(\bar X)=\frac{\sigma^2}{n}")

    st.latex(r"\bar X \to \mu")

    st.info(
        "第一種版本的重點是估計外側機率；"
        "第二種版本的重點是樣本平均數會越來越穩定。"
    )