import streamlit as st


from ui.plots import (
    plot_population,
    plot_sample_means,
    plot_standardized_z,
    plot_ecdf_vs_standard_normal_cdf,
)
from core.simulation import (
    simulate_clt,
    simulate_population,
    ks_test_standard_normal,
)

def render_clt_page(state) -> None:
    st.header("3. 中央極限定理 CLT")

    st.sidebar.divider()
    st.sidebar.header("CLT 參數")

    n_clt = st.sidebar.slider(
        "每次抽樣樣本數 n",
        2,
        500,
        30,
    )

    repeat = st.sidebar.slider(
        "重複抽樣次數",
        100,
        20000,
        5000,
        step=100,
    )

    population_x = simulate_population(state.sample, 10000)

    means, z_values = simulate_clt(
        sample=state.sample,
        true_mean=state.true_mean,
        true_var=state.true_var,
        n=n_clt,
        repeat=repeat,
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "步驟 1：母體分布",
        "步驟 2：樣本平均 X̄",
        "步驟 3：標準化 Z",
        "步驟 4：KS 檢定",
    ])

    with tab1:
        fig = plot_population(population_x, state.true_mean)
        st.pyplot(fig, use_container_width=True)

        st.markdown(
            """
先看原始資料 \(X\) 的分布。它可以是偏態、均勻或常態。
"""
        )

    with tab2:
        fig = plot_sample_means(means, state.true_mean)
        st.pyplot(fig, use_container_width=True)

        st.markdown(
            r"""
這裡直接畫很多次抽樣得到的樣本平均：

$$
\bar X
$$

未標準化時，它會集中在母體平均附近。
"""
        )

    with tab3:
        fig = plot_standardized_z(z_values)
        st.pyplot(fig, use_container_width=True)

        st.markdown(
            r"""
標準化公式：

$$
Z =
\frac{\bar X - \mu}{\sigma / \sqrt n}
$$

中央極限定理說明：

$$
Z \xrightarrow{d} N(0,1)
$$

"""
        )

    with tab4:
        st.subheader("KS 檢定：Z 是否接近標準常態分布？")

        ks_stat, p_value = ks_test_standard_normal(z_values)

        col1, col2 = st.columns(2)

        col1.metric("KS Statistic", f"{ks_stat:.4f}")
        col2.metric("p-value", f"{p_value:.4f}")

        fig = plot_ecdf_vs_standard_normal_cdf(z_values)
        st.pyplot(fig, use_container_width=True)

        st.markdown(
            r"""
### 檢定假設

$$
H_0: Z \sim N(0,1)
$$

$$
H_1: Z \not\sim N(0,1)
$$

其中：

$$
Z =
\frac{\bar X - \mu}{\sigma / \sqrt n}
$$

### 如何解讀？

- KS Statistic 越小，代表 \(Z\) 的分布越接近 \(N(0,1)\)
- p-value 越大，代表越沒有證據拒絕 \(H_0\)
- 如果 p-value 很小，代表目前的 \(Z\) 和標準常態仍有明顯差異


### KS Statistic 計算公式

KS 檢定統計量定義為：

$$
D_n =
\sup_x
\left|
F_n(x) - F_0(x)
\right|
$$

其中：

- $F_n(x)$：樣本 $Z_1,\dots,Z_n$ 的經驗分布函數 ECDF
- $F_0(x)$：理論標準常態分布 $N(0,1)$ 的累積分布函數 CDF
- $\sup_x$：在所有 $x$ 上取最大差距

### 直觀意思

> KS Statistic 就是在找「樣本分布」和「理論常態分布」之間最大的垂直距離。

所以：

- $D_n$ 越小，代表越接近 $N(0,1)$
- $D_n$ 越大，代表差異越明顯

"""
        )