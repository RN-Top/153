import time
from datetime import datetime
import numpy as np
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="The 153 Celestial Clock",
    page_icon="🕰️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    .stApp {
        background-color: #070d19;
        color: #f4e7c3;
    }
    h1, h2, h3 {
        color: #e6c27a !important;
        font-family: 'Georgia', serif;
    }
    .metric-card {
        background: linear-gradient(145deg, #0d172a, #111f38);
        border: 1px solid #8a6d3b;
        border-radius: 10px;
        padding: 14px 18px;
        text-align: center;
        margin-bottom: 10px;
    }
    .metric-title {
        font-size: 0.82rem;
        color: #b8a378;
        letter-spacing: 1px;
        text-transform: uppercase;
    }
    .metric-value {
        font-size: 1.4rem;
        font-weight: bold;
        color: #f7d98c;
        font-family: 'Georgia', serif;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "manual_node" not in st.session_state:
    st.session_state.manual_node = 153
if "sim_node" not in st.session_state:
    st.session_state.sim_node = 1.0
if "sim_running" not in st.session_state:
    st.session_state.sim_running = True


def triangular(n: int) -> int:
    return n * (n + 1) // 2


def node_to_hour_and_pos(node_float: float):
    node_clamped = max(1.0, min(153.0, node_float))
    active_hour = 1
    for h in range(1, 18):
        if node_clamped <= triangular(h):
            active_hour = h
            break
    prev_t = triangular(active_hour - 1)
    curr_t = triangular(active_hour)
    row_span = max(1, curr_t - prev_t)
    frac_in_row = (node_clamped - prev_t) / row_span
    continuous_hour = (active_hour - 1) + frac_in_row
    return active_hour, continuous_hour


def cube_digit_chain(n: int):
    chain = [n]
    seen = {n}
    curr = n
    while True:
        nxt = sum(int(d) ** 3 for d in str(curr))
        chain.append(nxt)
        if nxt in seen:
            break
        seen.add(nxt)
        curr = nxt
    return chain


st.title("🕰️ THE 153 CELESTIAL CLOCK")
st.caption("SEVENTEEN HOURS OF THE UNBROKEN NET • JOHN 21:11 • MATTHEW 1:17 (3 × 14 = 42)")

mode = st.radio(
    "Select Operating Mode:",
    ["Manual Hand & Node Control", "Live Real-Time Clock", "Fast-Forward Cycle Simulation"],
    horizontal=True,
)

lit_nodes_exact = 153
active_gen_42 = 42

if mode == "Manual Hand & Node Control":
    btn_c1, btn_c2, btn_c3, btn_c4, btn_c5 = st.columns(5)
    with btn_c1:
        if st.button("◀ Prev Node (-1)", use_container_width=True):
            st.session_state.manual_node = 153 if st.session_state.manual_node <= 1 else st.session_state.manual_node - 1
    with btn_c2:
        if st.button("Next Node (+1) ▶", use_container_width=True):
            st.session_state.manual_node = 1 if st.session_state.manual_node >= 153 else st.session_state.manual_node + 1
    with btn_c3:
        if st.button("Jump: Mary (Gen 41)", use_container_width=True):
            st.session_state.manual_node = 149
    with btn_c4:
        if st.button("Jump: 153 Crown", use_container_width=True):
            st.session_state.manual_node = 153
    with btn_c5:
        if st.button("Reset to Node 1", use_container_width=True):
            st.session_state.manual_node = 1

    slider_val = st.slider(
        "Drag to Move Clock Hands Manually
