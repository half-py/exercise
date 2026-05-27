from dataclasses import dataclass
from typing import Callable

import numpy as np
import streamlit as st

from core.distributions import create_distribution_from_sidebar


@dataclass
class AppState:
    page: str
    dist_name: str
    true_mean: float
    true_var: float
    sample: Callable[[int], np.ndarray]


def render_sidebar() -> AppState:
    """渲染 sidebar，並集中管理全域狀態。"""

    page = st.sidebar.radio(
        "選擇頁面",
        ["母體分布", "弱大數法則 WLLN", "中央極限定理 CLT"],
    )

    st.sidebar.divider()
    st.sidebar.header("母體分布設定")

    seed = st.sidebar.slider("隨機種子", 0, 9999, 0)
    rng = np.random.default_rng(seed)

    dist_config = create_distribution_from_sidebar(rng)

    return AppState(
        page=page,
        dist_name=dist_config.dist_name,
        true_mean=dist_config.true_mean,
        true_var=dist_config.true_var,
        sample=dist_config.sample,
    )
