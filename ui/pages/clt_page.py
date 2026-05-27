import streamlit as st

from core.simulation import simulate_clt, simulate_population
from ui.plots import plot_population, plot_sample_means, plot_standardized_z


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

    tab1, tab2, tab3 = st.tabs([
        "步驟 1：母體分布",
        "步驟 2：樣本平均 X̄",
        "步驟 3：標準化 Z",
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
