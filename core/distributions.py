from dataclasses import dataclass
from typing import Callable

import numpy as np
import streamlit as st


@dataclass
class DistributionConfig:
    dist_name: str
    true_mean: float
    true_var: float
    sample: Callable[[int], np.ndarray]


def create_distribution_from_sidebar(rng: np.random.Generator) -> DistributionConfig:
    """在 sidebar 建立母體分布，並回傳抽樣函數與理論平均、變異數。"""

    dist_name = st.sidebar.selectbox(
        "選擇母體分布",
        ["Exponential", "Uniform", "Normal"],
    )

    if dist_name == "Exponential":
        scale = st.sidebar.slider("指數分布 scale", 0.1, 10.0, 2.0, step=0.1)

        true_mean = scale
        true_var = scale**2

        def sample(size: int) -> np.ndarray:
            return rng.exponential(scale=scale, size=size)

    elif dist_name == "Uniform":
        a = st.sidebar.slider("Uniform 下界 a", -10.0, 10.0, 0.0, step=0.5)
        b = st.sidebar.slider("Uniform 上界 b", a + 0.5, 20.0, 4.0, step=0.5)

        true_mean = (a + b) / 2
        true_var = (b - a) ** 2 / 12

        def sample(size: int) -> np.ndarray:
            return rng.uniform(a, b, size=size)

    else:
        mu = st.sidebar.slider("Normal 平均數 μ", -10.0, 10.0, 0.0, step=0.5)
        sigma = st.sidebar.slider("Normal 標準差 σ", 0.1, 10.0, 2.0, step=0.1)

        true_mean = mu
        true_var = sigma**2

        def sample(size: int) -> np.ndarray:
            return rng.normal(mu, sigma, size=size)

    return DistributionConfig(
        dist_name=dist_name,
        true_mean=true_mean,
        true_var=true_var,
        sample=sample,
    )
