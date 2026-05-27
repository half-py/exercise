import streamlit as st

from core.simulation import simulate_wlln
from ui.plots import plot_wlln_error, plot_wlln_mean


def render_wlln_page(state) -> None:
    st.header("2. 弱大數法則 WLLN")

    st.sidebar.divider()
    st.sidebar.header("WLLN 參數")

    n_wlln = st.sidebar.slider(
        "樣本數 n",
        100,
        50000,
        10000,
        step=100,
    )

    sample_mean, error = simulate_wlln(
        sample=state.sample,
        true_mean=state.true_mean,
        n=n_wlln,
    )

    tab1, tab2 = st.tabs([
        "樣本平均收斂",
        "誤差變化",
    ])

    with tab1:
        fig = plot_wlln_mean(sample_mean, state.true_mean)
        st.pyplot(fig, use_container_width=True)

    with tab2:
        fig = plot_wlln_error(error)
        st.pyplot(fig, use_container_width=True)

    st.markdown(
        r"""
### 解釋

弱大數法則說明：

$$
\bar X_n \xrightarrow{P} \mu
$$

意思是當樣本數越來越大時，樣本平均會越來越接近母體平均。

"""
    )
