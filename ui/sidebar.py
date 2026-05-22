import streamlit as st


def sidebar_controls():
    """
    側邊欄參數控制區。

    回傳：
        mu    : 母體平均數
        sigma : 母體標準差
        k     : 標準差倍數
        N     : 單一隨機變數版本的抽樣數
        n     : 樣本平均數版本中，每組樣本的大小
        M     : 樣本平均數版本的重複實驗次數
        seed  : 隨機種子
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

    k = st.sidebar.slider(
        "標準差倍數 k",
        min_value=0.5,
        max_value=5.0,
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

    return mu, sigma, k, N, n, M, seed