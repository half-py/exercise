import streamlit as st


def show_intro():
    """
    顯示頁面標題與兩種柴比雪夫不等式公式。
    """

    st.title("柴比雪夫不等式互動示範")

    st.markdown("## 版本一：單一隨機變數 X")

    st.latex(r"P(|X-\mu|\ge C)\le \frac{\sigma^2}{C^2}")

    st.markdown("## 版本二：樣本平均數 X̄")

    st.latex(r"P(|\bar X-\mu|\ge C)\le \frac{\sigma^2}{nC^2}")

    st.markdown("### 差別在於：")

    st.latex(r"X \text{ 是單一觀測值}")

    st.latex(r"\bar X \text{ 是 } n \text{ 個觀測值的平均}")


def sidebar_controls():
    """
    側邊欄參數控制區。
    """

    st.sidebar.header("參數設定")

    mu = st.sidebar.slider(
        "母體平均數 μ",
        min_value=-20.0,
        max_value=20.0,
        value=10.0,
        step=0.5
    )

    sigma = st.sidebar.slider(
        "母體標準差 σ",
        min_value=0.5,
        max_value=10.0,
        value=3.0,
        step=0.5
    )

    C = st.sidebar.slider(
        "距離 C",
        min_value=0.5,
        max_value=15.0,
        value=2.0,
        step=0.5
    )

    N = st.sidebar.slider(
        "單一觀測值版本：抽樣數 N",
        min_value=1000,
        max_value=100000,
        value=10000,
        step=1000
    )

    n = st.sidebar.slider(
        "樣本平均數版本：每組樣本數 n",
        min_value=2,
        max_value=300,
        value=30,
        step=1
    )

    M = st.sidebar.slider(
        "樣本平均數版本：重複實驗次數 M",
        min_value=1000,
        max_value=100000,
        value=10000,
        step=1000
    )

    seed = st.sidebar.number_input(
        "隨機種子",
        min_value=0,
        max_value=999999,
        value=42,
        step=1
    )

    return mu, sigma, C, N, n, M, seed


def show_single_variable_result(mu, sigma, C, outside_ratio, chebyshev_bound):
    """
    顯示單一隨機變數版本的數值結果。
    """

    var = sigma**2

    st.subheader("版本一：單一隨機變數 X")

    st.latex(r"P(|X-\mu|\ge C)\le \frac{\sigma^2}{C^2}")

    st.markdown("目前參數：")

    st.latex(rf"\mu={mu},\quad \sigma={sigma},\quad C={C}")

    st.latex(rf"\sigma^2={var:.4f}")

    st.metric(
        label="實際比例 P(|X - μ| ≥ C)",
        value=f"{outside_ratio:.4f}"
    )

    st.metric(
        label="柴比雪夫上界 σ² / C²",
        value=f"{chebyshev_bound:.4f}"
    )


def show_sample_mean_result(mu, sigma, C, n, var_xbar, outside_ratio, chebyshev_bound):
    """
    顯示樣本平均數版本的數值結果。
    """

    st.subheader("版本二：樣本平均數 X̄")

    st.latex(r"P(|\bar X-\mu|\ge C)\le \frac{\sigma^2}{nC^2}")

    st.markdown("目前參數：")

    st.latex(rf"\mu={mu},\quad \sigma={sigma},\quad n={n},\quad C={C}")

    st.latex(rf"\operatorname{{Var}}(\bar X)=\frac{{\sigma^2}}{{n}}={var_xbar:.4f}")

    st.metric(
        label="實際比例 P(|X̄ - μ| ≥ C)",
        value=f"{outside_ratio:.4f}"
    )

    st.metric(
        label="柴比雪夫上界 σ² / (nC²)",
        value=f"{chebyshev_bound:.4f}"
    )


def show_explanation():
    """
    顯示底部教學說明。
    """

    st.markdown("---")

    st.subheader("觀察重點")

    st.markdown("### 1. 單一觀測值 X 本身不會收斂到 μ")

    st.write(
        "即使抽樣數 N 很大，每一個新的觀測值 X_i 仍然可能離 μ 很遠。"
    )

    st.write(
        "會收斂的是樣本外側比例："
    )

    st.latex(
        r"\frac{1}{N}\sum_{i=1}^{N} I(|X_i-\mu|\ge C)"
        r"\to P(|X-\mu|\ge C)"
    )

    st.write(
        "所以第一張圖中，N 增加時，穩定的是外側比例，不是單一 X 本身。"
    )

    st.markdown("### 2. 樣本平均數 X̄ 會收斂到 μ")

    st.write(
        "因為樣本平均數的變異數會隨著 n 變大而下降："
    )

    st.latex(r"\operatorname{Var}(\bar X)=\frac{\sigma^2}{n}")

    st.write(
        "因此當 n 越大，樣本平均數的分布會越集中。"
    )

    st.latex(r"\bar X \to \mu")

    st.write(
        "所以第二張圖會比第一張圖更窄，而且 n 越大會越集中。"
    )