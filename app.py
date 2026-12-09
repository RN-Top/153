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
        font-size: 0.85rem;
        color: #b8a378;
        letter-spacing: 1px;
        text-transform: uppercase;
    }
    .metric-value {
        font-size: 1.5rem;
        font-weight: bold;
        color: #f7d98c;
        font-family: 'Georgia', serif;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("🕰️ THE 153 CELESTIAL CLOCK")
st.caption("SEVENTEEN HOURS OF THE UNBROKEN NET • JOHN 21:11 • MATTHEW 1:17 (3 × 14 = 42)")

# Controls
col_ctrl1, col_ctrl2, col_ctrl3, col_ctrl4 = st.columns([1.2, 1.2, 1.2, 1.4])
with col_ctrl1:
    mode = st.radio("Clock Mode", ["Live Cosmic Time", "Manual Hour Scrub"], horizontal=True)
with col_ctrl2:
    if mode == "Manual Hour Scrub":
        selected_step = st.slider("Select Hour Node (1 to 17)", 1, 17, 17)
    else:
        auto_tick = st.checkbox("Live Second Sweep", value=False)
        selected_step = None
with col_ctrl3:
    show_net = st.checkbox("153-Node Triangle Net", value=True)
    show_vesica = st.checkbox("Vesica Piscis Rings", value=True)
with col_ctrl4:
    show_lunar_42 = st.checkbox("42-Generation Lunar Ring", value=True)
    highlight_mary = st.checkbox("Highlight 14th Bridge (Mary)", value=True)


def triangular(n: int) -> int:
    return n * (n + 1) // 2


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


# Determine current dial positions
now = datetime.now()
if mode == "Live Cosmic Time":
    # Map 24h cycle proportionally onto the 17-hour celestial dial
    day_fraction = (now.hour * 3600 + now.minute * 60 + now.second) / 86400.0
    hour_pos = day_fraction * 17.0
    sub_pos = ((now.minute * 60 + now.second) / 3600.0) * 17.0
    sec_pos = (now.second / 60.0) * 17.0
    active_node = int(np.floor(hour_pos)) + 1
    if active_node > 17:
        active_node = 17
else:
    active_node = selected_step
    hour_pos = float(selected_step)
    sub_pos = (selected_step / 17.0) * 17.0
    sec_pos = 0.0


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

    # Fine 153-tick outer graduation ring
    for i in range(153):
        ang = np.pi / 2 - (2 * np.pi * i / 153)
        r_in = 1.00
        r_out = 1.055 if i % 9 == 0 else 1.03
        w = 1.8 if i % 9 == 0 else 0.8
        fig.add_trace(
            go.Scatter(
                x=[r_in * np.cos(ang), r_out * np.cos(ang)],
                y=[r_in * np.sin(ang), r_out * np.sin(ang)],
                mode="lines",
                line=dict(color="#c9a45c", width=w),
                hoverinfo="skip",
                showlegend=False,
            )
        )

    # 2. 42-Generation / 14-Day Lunar Orbit Ring (Matthew 1:17)
    if show_lunar_42:
        gen_x, gen_y, gen_colors, gen_sizes, gen_hover = [], [], [], [], []
        for g in range(1, 43):
            # Place Generation 42 (Christ) and 41 (Mary / 14th of Cycle III) near the top apex
            ang = np.pi / 2 - (2 * np.pi * (g % 42) / 42)
            r_gen = 0.66
            cycle_num = (g - 1) // 14 + 1
            pos_in_cycle = (g - 1) % 14 + 1

            gen_x.append(r_gen * np.cos(ang))
            gen_y.append(r_gen * np.sin(ang))

            if highlight_mary and g == 41:
                gen_colors.append("#ffdf73")
                gen_sizes.append(13)
                gen_hover.append(
                    f"Gen {g}/42 (Cycle {cycle_num}, Day/Step {pos_in_cycle}/14): MARY — The 14th Generative Bridge (ex hēs)"
                )
            elif g in (14, 28, 42):
                gen_colors.append("#7dd3fc")
                gen_sizes.append(10)
                label = {14: "David (14)", 28: "Babylon Exile (28)", 42: "Christ / Full Moon (42)"}[g]
                gen_hover.append(f"Gen {g}/42 (Cycle {cycle_num}, Step {pos_in_cycle}/14): {label}")
            else:
                gen_colors.append("#6b7fa3")
                gen_sizes.append(6)
                gen_hover.append(f"Gen {g}/42 • Cycle {cycle_num} • Lunar Step {pos_in_cycle}/14")

        fig.add_trace(
            go.Scatter(
                x=gen_x,
                y=gen_y,
                mode="markers",
                marker=dict(color=gen_colors, size=gen_sizes, line=dict(color="#070d19", width=1)),
                text=gen_hover,
                hoverinfo="text",
                name="42 Generations",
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

                is_lit = (r_idx + 1) <= active_node
                node_colors.append("#fff2b2" if is_lit else "#2e3d59")
                node_sizes.append(6.5 if is_lit else 4.0)
                node_hover.append(
                    f"Node #{counter} / 153 • Row {r_idx + 1} (T_{r_idx + 1} = {triangular(r_idx + 1)})"
                )
                counter += 1
            rows.append(row_pts)

        # Connect lattice edges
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
                line=dict(color="rgba(230, 194, 122, 0.32)", width=1.0),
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
        # Place 17 directly at 12 o'clock (pi/2), and 1..16 clockwise around the dial
        step_index = 0 if h == 17 else h
        ang = np.pi / 2 - (2 * np.pi * step_index / 17)
        r_num = 0.88

        # Radial spoke dividers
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

        if is_apex:
            fig.add_trace(
                go.Scatter(
                    x=[r_num * np.cos(ang)],
                    y=[r_num * np.sin(ang)],
                    mode="markers",
                    marker=dict(
                        size=46,
                        color="#1b2944",
                        line=dict(color="#ffd97d", width=2.8),
                    ),
                    hovertext=f"Hour 17 (Apex): T_17 = 153 — The Unbroken Net (John 21:11)",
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
        step_idx = 0.0 if pos_17 == 17 else pos_17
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

    draw_hand(hour_pos, 0.48, 4.5, "#f7d98c")
    draw_hand(sub_pos, 0.68, 2.5, "#ffe9a8")
    if mode == "Live Cosmic Time":
        draw_hand(sec_pos, 0.73, 1.2, "#7dd3fc")

    # Center Pivot Gear Jewel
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
        xaxis=dict(range=[-1.15, 1.15], visible=False, scaleanchor="y", scaleratio=1),
        yaxis=dict(range=[-1.15, 1.15], visible=False),
    )
    return fig


left_col, right_col = st.columns([1.65, 1.0])

with left_col:
    st.plotly_chart(build_clock_figure(), use_container_width=True, config={"displayModeBar": False})

with right_col:
    t_curr = triangular(active_node)
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-title">Active Celestial Hour</div>
            <div class="metric-value">Hour {active_node} of 17 &nbsp;•&nbsp; T<sub>{active_node}</sub> = {t_curr}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("1. The 17th Triangular Net (1:17 → 153)")
    st.write(
        f"Summing every step from **1** through **{active_node}** fills **{t_curr}** of the **153** nodes "
        f"(`1 + 2 + ... + 17 = 153`). At Hour 17, the net closes completely at the top crown."
    )

    st.subheader("2. Mary as the 14th Bridge (Matthew 1:17)")
    st.write(
        "The inner 42-node ring maps **three 14-day lunar half-cycles** (`3 × 14 = 42`). "
        "Because Cycle III lists only 13 men from Shealtiel to Jesus and breaks the active *egennēsen* ('begat') "
        "verb at Joseph into the feminine singular passive *ex hēs egennēthē* ('of whom was born'), "
        "**Mary stands at Node 41 (Step 14 of Cycle III)** bridging the exile into Messiah."
    )

    st.subheader("3. Cubic Attractor Basin (42 → 153)")
    test_num = st.number_input("Test any multiple of 3 (default 42):", min_value=3, max_value=9999, value=42, step=3)
    chain = cube_digit_chain(int(test_num))
    chain_str = " → ".join(str(x) for x in chain)
    st.code(f"Cube-Digit Orbit: {chain_str}", language="text")
    st.caption("4³ + 2³ = 72  →  7³ + 2³ = 351  →  3³ + 5³ + 1³ = 153 (Permanent Fixed Point)")

if mode == "Live Cosmic Time" and auto_tick:
    time.sleep(1)
    st.rerun()
