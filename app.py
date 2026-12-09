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

# Custom Celestial Gold & Midnight Navy Styling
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

# Initialize Session State for Manual & Simulation Controls
if "manual_node" not in st.session_state:
    st.session_state.manual_node = 153
if "sim_node" not in st.session_state:
    st.session_state.sim_node = 1.0
if "sim_running" not in st.session_state:
    st.session_state.sim_running = True


def triangular(n: int) -> int:
    return n * (n + 1) // 2


def node_to_hour_and_pos(node_float: float):
    """Map a continuous 1..153 node count onto the 17-hour triangular dial."""
    node_clamped = max(1.0, min(153.0, node_float))
    # Find which row (1..17) this node sits in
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

# Top Mode Selector
mode = st.radio(
    "Select Operating Mode:",
    ["Manual Hand & Node Control", "Live Real-Time Clock", "Fast-Forward Cycle Simulation"],
    horizontal=True,
)

# Mode-Specific Interactive Controls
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
            # Proportional node for 41/42 of the cycle (~149)
            st.session_state.manual_node = 149
    with btn_c4:
        if st.button("Jump: 153 Crown", use_container_width=True):
            st.session_state.manual_node = 153
    with btn_c5:
        if st.button("Reset to Node 1", use_container_width=True):
            st.session_state.manual_node = 1

    slider_val = st.slider(
        "Drag to Move Clock Hands Manually (Node 1 → 153):",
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
    live_c1, live_c2 = st.columns([1.2, 2.0])
    with live_c1:
        live_tick = st.toggle("Run Live Second Sweep", value=True)
    with live_c2:
        now = datetime.now()
        st.info(f"Live System Time: **{now.strftime('%I:%M:%S %p')}** — Running live across the 17-Hour Celestial Dial")

    day_fraction = (now.hour * 3600 + now.minute * 60 + now.second + now.microsecond / 1e6) / 86400.0
    hour_pos = day_fraction * 17.0
    sub_pos = ((now.minute * 60 + now.second) / 3600.0) * 17.0
    sec_pos = ((now.second + now.microsecond / 1e6) / 60.0) * 17.0
    active_node = min(17, int(np.floor(hour_pos)) + 1)
    lit_nodes_exact = max(1, min(153, int(np.ceil(day_fraction * 153.0))))
    active_gen_42 = max(1, min(42, int(np.ceil(day_fraction * 42.0))))

else:  # Fast-Forward Cycle Simulation
    sim_c1, sim_c2, sim_c3 = st.columns([1.0, 1.4, 1.4])
    with sim_c1:
        if st.button("⏯ Play / Pause", use_container_width=True):
            st.session_state.sim_running = not st.session_state.sim_running
    with sim_c2:
        sim_speed = st.select_slider("Sweep Speed (Nodes / Tick)", options=[0.5, 1.0, 2.0, 4.0, 8.0], value=1.5)
    with sim_c3:
        if st.button("↺ Restart Cycle from 1", use_container_width=True):
            st.session_state.sim_node = 1.0

    curr_sim = st.session_state.sim_node
    lit_nodes_exact = int(np.floor(curr_sim))
    active_node, hour_pos = node_to_hour_and_pos(curr_sim)
    sub_pos = ((curr_sim % 9.0) / 9.0) * 17.0
    sec_pos = ((curr_sim % 1.0)) * 17.0
    active_gen_42 = max(1, min(42, int(np.ceil((curr_sim / 153.0) * 42.0))))

# Layer Visibility Toggles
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

    # 1. Outer & Inner Concentric Bezel Rings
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

    # Fine 153-tick outer graduation ring (illuminated up to lit_nodes_exact)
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

    # 2. 42-Generation / 14-Day Lunar Orbit Ring (Matthew 1:17)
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
                    f"Gen {g}/42 (Cycle {cycle_num}, Step {pos_in_cycle}/14): MARY — The 14th Generative Bridge (ex hēs)"
                )
            elif g in (14, 28, 42):
                gen_colors.append("#7dd3fc")
                gen_sizes.append(11)
                label = {14: "David (14)", 28: "Babylon Exile (28)", 42: "Christ / Full Moon (42)"}[g]
                gen_hover.append(f"Gen {g}/42 (Cycle {cycle_num}, Step {pos_in_cycle}/14): {label}")
            elif g <= active_gen_42:
                gen_colors.append("#d9b873")
                gen_sizes.append(7.5)
                gen_hover.append(f"Gen {g}/42 • Cycle {cycle_num} • Lunar Step {pos_in_cycle}/14 [ACTIVE]")
            else:
                gen_colors.append("#364563")
                gen_sizes.append(5.5)
                gen_hover.append(f"Gen {g}/42 • Cycle {cycle_num} • Lunar Step {pos_in_cycle}/14")

        fig.add_trace(
            go.Scatter(
                x=gen_x,
                y=gen_y,
                mode="markers",
                marker=dict(color=gen_colors, size=gen_sizes, line=dict(color="#070d19", width=1)),
                text=gen_hover,
                hoverinfo="text",
                showlegend=False,
            )
        )

    # 3. Vesica Piscis Circles
    if show_vesica:
        r_v = 0.36
        offset = 0.18
        for cx in (-offset, offset):
            fig.add_trace(
                go.Scatter(
                    x=cx + r_v * np.cos(theta),
                    y=r_v * np.sin(theta),
                    mode="lines",
                    line=dict(color="rgba(247, 217, 140, 0.55)", width=1.8),
                    hoverinfo="skip",
                    showlegend=False,
                )
            )

    # 4. 153-Node Equilateral Triangular Lattice (Rows 1 to 17)
    if show_net:
        apex_y = 0.56
        base_y = -0.44
        height = apex_y - base_y
        half_base = height / np.sqrt(3)

        rows = []
        all_x, all_y, node_hover, node_colors, node_sizes = [], [], [], [], []
        counter = 1

        for r_idx in range(17):
            frac = r_idx / 16.0
            y = apex_y - frac * height
            count_in_row = r_idx + 1
            row_pts = []
            for c_idx in range(count_in_row):
                x = 0.0 if count_in_row == 1 else -frac * half_base + (2 * frac * half_base) * (c_idx / (count_in_row - 1))
                row_pts.append((x, y))
                all_x.append(x)
                all_y.append(y)

                is_current_head = counter == lit_nodes_exact
                is_lit = counter <= lit_nodes_exact
                if is_current_head:
                    node_colors.append("#7dd3fc")
                    node_sizes.append(10.5)
                elif is_lit:
                    node_colors.append("#fff2b2")
                    node_sizes.append(6.5)
                else:
                    node_colors.append("#2a3852")
                    node_sizes.append(4.0)

                node_hover.append(
                    f"Node #{counter} / 153 • Row {r_idx + 1} (T_{r_idx + 1} = {triangular(r_idx + 1)})"
                )
                counter += 1
            rows.append(row_pts)

        edge_x, edge_y = [], []
        for r_idx in range(16):
            for c_idx in range(r_idx + 1):
                p0 = rows[r_idx][c_idx]
                p_left = rows[r_idx + 1][c_idx]
                p_right = rows[r_idx + 1][c_idx + 1]
                edge_x.extend([p0[0], p_left[0], None, p0[0], p_right[0], None, p_left[0], p_right[0], None])
                edge_y.extend([p0[1], p_left[1], None, p0[1], p_right[1], None, p_left[1], p_right[1], None])

        fig.add_trace(
            go.Scatter(
                x=edge_x,
                y=edge_y,
                mode="lines",
                line=dict(color="rgba(230, 194, 122, 0.30)", width=1.0),
                hoverinfo="skip",
                showlegend=False,
            )
        )
        fig.add_trace(
            go.Scatter(
                x=all_x,
                y=all_y,
                mode="markers",
                marker=dict(color=node_colors, size=node_sizes),
                text=node_hover,
                hoverinfo="text",
                showlegend=False,
            )
        )

    # 5. The 17 Hour Markers (T_1 = 1 to T_17 = 153 at 12 o'clock Apex)
    for h in range(1, 18):
        step_index = 0 if h == 17 else h
        ang = np.pi / 2 - (2 * np.pi * step_index / 17)
        r_num = 0.88

        ang_div = ang + np.pi / 17
        fig.add_trace(
            go.Scatter(
                x=[0.76 * np.cos(ang_div), 1.00 * np.cos(ang_div)],
                y=[0.76 * np.sin(ang_div), 1.00 * np.sin(ang_div)],
                mode="lines",
                line=dict(color="#6e5730", width=1.1),
                hoverinfo="skip",
                showlegend=False,
            )
        )

        is_apex = h == 17
        is_selected = h == active_node
        t_val = triangular(h)

        if is_apex or is_selected:
            fig.add_trace(
                go.Scatter(
                    x=[r_num * np.cos(ang)],
                    y=[r_num * np.sin(ang)],
                    mode="markers",
                    marker=dict(
                        size=44 if is_apex else 38,
                        color="#1b2944",
                        line=dict(color="#ffd97d" if is_apex else "#7dd3fc", width=2.5),
                    ),
                    hovertext=f"Hour {h}: T_{h} = {t_val}",
                    hoverinfo="text",
                    showlegend=False,
                )
            )

        fig.add_annotation(
            x=r_num * np.cos(ang),
            y=r_num * np.sin(ang) + 0.022,
            text=f"<b>{h}</b>",
            showarrow=False,
            font=dict(
                size=18 if is_apex else (16 if is_selected else 14),
                color="#fff3b8" if (is_apex or is_selected) else "#f0d492",
                family="Georgia",
            ),
        )
        fig.add_annotation(
            x=r_num * np.cos(ang),
            y=r_num * np.sin(ang) - 0.032,
            text=f"T<sub>{h}</sub>={t_val}",
            showarrow=False,
            font=dict(
                size=10,
                color="#ffd97d" if (is_apex or is_selected) else "#9eb0cf",
            ),
        )

    # 6. Ornate Celestial Clock Hands
    def draw_hand(pos_17, length, width, color):
        step_idx = pos_17 % 17.0
        ang = np.pi / 2 - (2 * np.pi * step_idx / 17.0)
        fig.add_trace(
            go.Scatter(
                x=[-0.08 * np.cos(ang), length * np.cos(ang)],
                y=[-0.08 * np.sin(ang), length * np.sin(ang)],
                mode="lines",
                line=dict(color=color, width=width),
                hoverinfo="skip",
                showlegend=False,
            )
        )

    draw_hand(hour_pos, 0.48, 4.8, "#f7d98c")   # Primary Triangular Hour Hand
    draw_hand(sub_pos, 0.68, 2.6, "#ffe9a8")    # Secondary Cycle Hand
    draw_hand(sec_pos, 0.73, 1.4, "#7dd3fc")    # Fine Sweep Hand

    # Center Pivot Jewel
    fig.add_trace(
        go.Scatter(
            x=[0],
            y=[0],
            mode="markers",
            marker=dict(size=14, color="#f7d98c", line=dict(color="#070d19", width=2.5)),
            hovertext="Center Pivot: 153 Fixed Point",
            hoverinfo="text",
            showlegend=False,
        )
    )

    fig.update_layout(
        paper_bgcolor="#070d19",
        plot_bgcolor="#070d19",
        height=760,
        margin=dict(l=10, r=10, t=10, b=10),
        xaxis=dict(range=[-1.15, 1.15], visible=False, scale
