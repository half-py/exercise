import streamlit as st


def render_header() -> None:
    st.title("📊 統計極限定理互動教學")
    st.caption("從母體分布、弱大數法則到中央極限定理，觀察樣本平均如何產生統計規律。")


def render_info_cards(dist_name: str, true_mean: float, true_var: float) -> None:
    col1, col2, col3 = st.columns(3)

    col1.metric("目前分布", dist_name)
    col2.metric("母體平均數 μ", f"{true_mean:.3f}")
    col3.metric("母體變異數 σ²", f"{true_var:.3f}")
