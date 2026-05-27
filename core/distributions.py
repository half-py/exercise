# distributions.py

# dataclass:
# 用來快速建立「只拿來存資料」的類別
from dataclasses import dataclass

# Callable:
# 表示某個變數是一個「可被呼叫的函式」
from typing import Callable

import numpy as np
import streamlit as st


@dataclass
class DistributionConfig:
    """
    用來保存目前母體分布設定的資料類別。

    屬性說明：
    ----------
    dist_name:
        分布名稱

    true_mean:
        母體真實平均數 E[X]

    true_var:
        母體真實變異數 Var(X)

    sample:
        抽樣函式
        使用方式：
            sample(n)
        會回傳 n 個隨機樣本
    """

    dist_name: str
    true_mean: float
    true_var: float
    sample: Callable[[int], np.ndarray]


def create_distribution_from_sidebar(
    rng: np.random.Generator
) -> DistributionConfig:
    """
    在 Streamlit sidebar 建立母體分布設定。

    會：
    1. 讓使用者選擇分布
    2. 調整參數
    3. 建立對應抽樣函式
    4. 回傳 DistributionConfig
    """

    # selectbox:
    # 下拉式選單
    dist_name = st.sidebar.selectbox(
        "選擇母體分布",
        ["Exponential", "Uniform", "Normal"],
    )

    # =========================================================
    # 指數分布
    # =========================================================
    if dist_name == "Exponential":

        # scale = λ^-1
        # 指數分布平均數 = scale
        scale = st.sidebar.slider(
            "指數分布 scale",
            0.1,
            10.0,
            2.0,
            step=0.1
        )

        # 指數分布理論平均數
        true_mean = scale

        # 指數分布理論變異數
        true_var = scale**2

        def sample(size: int) -> np.ndarray:
            """
            從指數分布抽樣。

            size:
                要抽多少筆資料
            """

            return rng.exponential(
                scale=scale,
                size=size
            )

    # =========================================================
    # Uniform 分布
    # =========================================================
    elif dist_name == "Uniform":

        # Uniform 下界
        a = st.sidebar.slider(
            "Uniform 下界 a",
            -10.0,
            10.0,
            0.0,
            step=0.5
        )

        # Uniform 上界
        # 注意：
        # 下界至少要比 a 大 0.5
        b = st.sidebar.slider(
            "Uniform 上界 b",
            a + 0.5,
            20.0,
            4.0,
            step=0.5
        )

        # Uniform 理論平均數
        true_mean = (a + b) / 2

        # Uniform 理論變異數
        true_var = (b - a) ** 2 / 12

        def sample(size: int) -> np.ndarray:
            """
            從 Uniform(a,b) 抽樣。
            """

            return rng.uniform(
                a,
                b,
                size=size
            )

    # =========================================================
    # 常態分布
    # =========================================================
    else:

        # 平均數 μ
        mu = st.sidebar.slider(
            "Normal 平均數 μ",
            -10.0,
            10.0,
            0.0,
            step=0.5
        )

        # 標準差 σ
        sigma = st.sidebar.slider(
            "Normal 標準差 σ",
            0.1,
            10.0,
            2.0,
            step=0.1
        )

        # 常態分布理論平均數
        true_mean = mu

        # 常態分布理論變異數
        true_var = sigma**2

        def sample(size: int) -> np.ndarray:
            """
            從 Normal(μ,σ²) 抽樣。
            """

            return rng.normal(
                mu,
                sigma,
                size=size
            )

    # 建立設定物件並回傳
    return DistributionConfig(
        dist_name=dist_name,
        true_mean=true_mean,
        true_var=true_var,
        sample=sample,
    )
