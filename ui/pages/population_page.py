import streamlit as st

from core.simulation import simulate_population
from ui.plots import plot_population


def render_population_page(state) -> None:
    st.header("1. 母體分布")

    st.markdown(
        """
這一頁先觀察原始資料 \(X\) 的分布形狀。

後面的弱大數法則與中央極限定理，都是從這個母體分布中反覆抽樣。
"""
    )

    population_size = st.sidebar.slider(
        "母體視覺化樣本數",
        1000,
        50000,
        10000,
        step=1000,
    )

    x = simulate_population(state.sample, population_size)

    fig = plot_population(x, state.true_mean)
    st.pyplot(fig, use_container_width=True)

    
