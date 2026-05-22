import streamlit as st


def setup_page():
    """
    設定 Streamlit 頁面基本資訊。
    """

    st.set_page_config(
        page_title="柴比雪夫不等式互動示範",
        layout="wide"
    )


def inject_css():
    """
    注入簡單 CSS，讓頁面更像教學型 Dashboard。
    """

    st.markdown(
        """
        <style>
        .main-title {
            font-size: 42px;
            font-weight: 800;
            margin-bottom: 0.2rem;
        }

        .subtitle {
            font-size: 18px;
            color: #888888;
            margin-bottom: 1.5rem;
        }

        .section-card {
            padding: 1.2rem;
            border-radius: 14px;
            background-color: rgba(128, 128, 128, 0.08);
            border: 1px solid rgba(128, 128, 128, 0.18);
            margin-bottom: 1rem;
        }

        .formula-title {
            font-size: 22px;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )


def show_header():
    """
    顯示頁面最上方標題與簡短說明。
    """

    st.markdown(
        """
        <div class="main-title">柴比雪夫不等式互動示範</div>
        <div class="subtitle">
        用 Python 模擬比較「單一隨機變數 X」與「樣本平均數 X̄」兩種版本。
        目前版本改為用標準差倍數 k 觀察偏離程度。
        </div>
        """,
        unsafe_allow_html=True
    )


def show_parameter_cards(mu, sigma, k, C, N, n, M):
    """
    顯示目前參數摘要卡片。
    """

    col1, col2, col3, col4, col5, col6, col7 = st.columns(7)

    col1.metric("平均數 μ", f"{mu}")
    col2.metric("標準差 σ", f"{sigma}")
    col3.metric("倍數 k", f"{k}")
    col4.metric("距離 C=kσ", f"{C:.2f}")
    col5.metric("單一樣本數 N", f"{N}")
    col6.metric("每組樣本數 n", f"{n}")
    col7.metric("重複實驗 M", f"{M}")