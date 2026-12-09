import time
from datetime import datetime
import numpy as np
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="The 153 Celestial Clock",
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
        font-family: Georgia, serif;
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
        font-family: Georgia, serif;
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


st.title("THE 153 CELESTIAL CLOCK")
st.caption("SEVENTEEN HOURS OF THE UNBROKEN NET | JOHN 21:11 | MATTHEW 1:17 (3 x 14 = 42)")

mode = st.radio(
    "Select Operating Mode:",
    ["Manual Hand & Node Control", "Live Real-Time Clock", "Fast-Forward Cycle Simulation"],
    horizontal=True,
)

lit_nodes_exact = 153
active_gen_42 = 42

if mode == "Manual Hand & Node Control":
    c1, c2, c3, c4, c5 = st.columns(5)
    with c1:
        if st.button("Prev Node (-1)", use_container_width=True):
            st.session_state.manual_node = 153 if st.session_state.manual_node <= 1 else st.session_state.manual_node - 1
    with c2:
        if st.button("Next Node (+1)", use_container_width=True):
            st.session_state.manual_node = 1 if st.session_state.manual_node >= 153 else st.session_state.manual_node + 1
    with c3:
        if st.button("Jump: Mary (Gen 41)", use_container_width=True):
            st.session_state.manual_node = 149
    with c4:
        if st.button("Jump: 153 Crown", use_container_width=True):
            st.session_state.manual_node = 153
    with c5:
        if st.button("Reset to Node 1", use_container_width=True):
            st.session_state.manual_node = 1

    slider_val = st.slider(
        "Drag to Move Clock Hands Manually (Node 1 to 153):",
        min_value=1,
        max_value=153,
        value=st.session_state.manual_node,
        key="manual_slider",
    )
    st.session_state.manual_node = slider_val
    lit_nodes_exact = slider_val
    active_node, hour_pos = node_to_hour_and_pos(float(slider_val))
    sub_pos = ((slider_val % 9) / 9.0) * 17.0
    sec_pos = ((slider_val % 17) / 17.0) * 17.0
    active_gen_42 = max(1, min(42, int(np.ceil((slider_val / 153.0) * 42.0))))

elif mode == "Live Real-Time Clock":
    lc1, lc2 = st.columns([1.2, 2.0])
    with lc1:
        live_tick = st.toggle("Run Live Second Sweep", value=True)
    with lc2:
        now = datetime.now()
        st.info(f"Live System Time: {now.strftime('%I:%M:%S %p')} - Running across the 17-Hour Dial")

    day_fraction = (now.hour * 3600 + now.minute * 60 + now.second + now.microsecond / 1e6) / 86400.0
    hour_pos = day_fraction * 17.0
    sub_pos = ((now.minute * 60 + now.second) / 3600.0) * 17.0
    sec_pos = ((now.second + now.microsecond / 1e6) / 60.0) * 17.0
    active_node = min(17, int(np.floor(hour_pos)) + 1)
    lit_nodes_exact = max(1, min(153, int(np.ceil(day_fraction * 153.0))))
    active_gen_42 = max(1, min(42, int(np.ceil(day_fraction * 42.0))))

else:
    sc1, sc2, sc3 = st.columns([1.0, 1.4, 1.4])
    with sc1:
        if st.button("Play / Pause", use_container_width=True):
            st.session_state.sim_running = not st.session_state.sim_running
    with sc2:
        sim_speed = st.select_slider("Sweep Speed (Nodes / Tick)", options=[0.5, 1.0, 2.0, 4.0, 8.0], value=1.5)
    with sc3:
        if st.button("Restart Cycle from 1", use_container_width=True):
            st.session_state.sim_node = 1.0

    curr_sim = st.session_state.sim_node
    lit_nodes_exact = int(np.floor(curr_sim))
    active_node, hour_pos = node_to_hour_and_pos(curr_sim)
    sub_pos = ((curr_sim % 9.0) / 9.0) * 17.0
    sec_pos = (curr_sim % 1.0) * 17.0
    active_gen_42 = max(1, min(42, int(np.ceil((curr_sim / 153.0) * 42.0))))

opt1, opt2, opt3, opt4 = st.columns(4)
with opt1:
    show_net = st.checkbox("153-Node Triangle Net", value=True)
with opt2:
    show_vesica = st.checkbox("Vesica Piscis Rings", value=True)
with opt3:
    show_lunar_42 = st.checkbox("42-Generation Lunar Ring", value=True)
with opt4:
    highlight_mary = st.checkbox("Highlight 14th Bridge (Mary)", value=True)


def build_clock_figure():
    fig = go.Figure()
    theta = np.linspace(0, 2 * np.pi, 400)

    ring_specs = [
        (1.06, "#8a6d3b", 2.5, "solid"),
        (1.00, "#e6c27a", 3.0, "solid"),
        (0.76, "#c9a45c", 2.0, "solid"),
        (0.72, "#594829", 1.2, "dot"),
    ]
    for r, color, width, dash in ring_specs:
        fig.add_trace(
            go.Scatter(
                x=r * np.cos(theta),
                y=r * np.sin(theta),
                mode="lines",
                line=dict(color=color, width=width, dash=dash),
                hoverinfo="skip",
                showlegend=False,
            )
        )

    for i in range(153):
        ang = np.pi / 2 - (2 * np.pi * i / 153)
        r_in = 1.00
        r_out = 1.055 if i % 9 == 0 else 1.03
        w = 2.0 if i % 9 == 0 else 0.9
        tick_color = "#ffe494" if (i + 1) <= lit_nodes_exact else "#524328"
        fig.add_trace(
            go.Scatter(
                x=[r_in * np.cos(ang), r_out * np.cos(ang)],
                y=[r_in * np.sin(ang), r_out * np.sin(ang)],
                mode="lines",
                line=dict(color=tick_color, width=w),
                hoverinfo="skip",
                showlegend=False,
            )
        )

    if show_lunar_42:
        gen_x, gen_y, gen_colors, gen_sizes, gen_hover = [], [], [], [], []
        for g in range(1, 43):
            ang = np.pi / 2 - (2 * np.pi * (g % 42) / 42)
            r_gen = 0.66
            cycle_num = (g - 1) // 14 + 1
            pos_in_cycle = (g - 1) % 14 + 1

            gen_x.append(r_gen * np.cos(ang))
            gen_y.append(r_gen * np.sin(ang))

            if highlight_mary and g == 41:
                gen_colors.append("#ffdf73")
                gen_sizes.append(14 if active_gen_42 >= 41 else 11)
                gen_hover.append(
                    f"Gen {g}/42 (Cycle {cycle_num}, Step {pos_in_cycle}/14): MARY - The 14th Generative Bridge (ex hes)"
                )
            elif g in (14, 28, 42):
                gen_colors.append("#7dd3fc")
                gen_sizes.append(11)
                label = {14: "David (14)", 28: "Babylon Exile (28)", 42: "Christ / Full Moon (42)"}[g]
                gen_hover.append(f"Gen {g}/42 (Cycle {cycle_num}, Step {pos_in_cycle}/14): {label}")
            elif g <= active_gen_42:
                gen_colors.append("#d9b873")
                gen_sizes.append(7.5)
                gen_hover.append(f"Gen {g}/42 | Cycle {cycle_num} | Lunar Step {pos_in_cycle}/14 [ACTIVE]")
            else:
                gen_colors.append("#36
