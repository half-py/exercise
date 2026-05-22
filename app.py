import streamlit as st

from core.chebyshev import (
    simulate_single_variable,
    simulate_sample_mean
)

from ui.layout import (
    setup_page,
    inject_css,
    show_header
)

from ui.sidebar import sidebar_controls

from ui.pages import (
    show_formula_overview_page,
    show_single_variable_page,
    show_sample_mean_page,
    show_distribution_free_page,
    show_convergence_page
)

from ui.plots import setup_chinese_font


def main():
    """
    Streamlit 程式入口。

    這個檔案只負責：
    1. 初始化頁面
    2. 取得參數
    3. 呼叫核心模擬
    4. 組裝各個頁面
    """

    setup_page()
    setup_chinese_font()
    inject_css()
    show_header()

    # 從側邊欄取得使用者設定的參數
    mu, sigma, k, N, n, M, seed = sidebar_controls()

    # 版本一：單一隨機變數 X
    X, outside_ratio_X, bound_X, C = simulate_single_variable(
        mu=mu,
        sigma=sigma,
        k=k,
        N=N,
        seed=seed
    )

    # 版本二：樣本平均數 X_bar
    X_bar, outside_ratio_Xbar, bound_Xbar, var_xbar, C = simulate_sample_mean(
        mu=mu,
        sigma=sigma,
        k=k,
        n=n,
        M=M,
        seed=seed
    )

    # 建立分頁
    tab1, tab2, tab3, tab4, tab5 = st.tabs(
        [
            "公式總覽",
            "單一隨機變數 X",
            "樣本平均數 X_bar",
            "不限分布模擬",
            "收斂觀察"
        ]
    )

    with tab1:
        show_formula_overview_page()

    with tab2:
        show_single_variable_page(
            mu=mu,
            sigma=sigma,
            k=k,
            C=C,
            X=X,
            outside_ratio_X=outside_ratio_X,
            bound_X=bound_X
        )

    with tab3:
        show_sample_mean_page(
            mu=mu,
            sigma=sigma,
            k=k,
            C=C,
            n=n,
            X_bar=X_bar,
            outside_ratio_Xbar=outside_ratio_Xbar,
            bound_Xbar=bound_Xbar,
            var_xbar=var_xbar
        )

    with tab4:
        show_distribution_free_page(
            mu=mu,
            sigma=sigma,
            k=k,
            N=N,
            seed=seed
        )

    with tab5:
        show_convergence_page()


if __name__ == "__main__":
    main()