import streamlit as st

from ui.sidebar import render_sidebar
from ui.layout import render_header, render_info_cards
from ui.pages.population_page import render_population_page
from ui.pages.wlln_page import render_wlln_page
from ui.pages.clt_page import render_clt_page


st.set_page_config(
    page_title="統計極限定理視覺化",
    layout="wide",
)

state = render_sidebar()

render_header()
render_info_cards(
    dist_name=state.dist_name,
    true_mean=state.true_mean,
    true_var=state.true_var,
)

if state.page == "母體分布":
    render_population_page(state)

elif state.page == "弱大數法則 WLLN":
    render_wlln_page(state)

else:
    render_clt_page(state)
