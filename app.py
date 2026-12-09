import time
from datetime import datetime
import numpy as np
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="The 153 Celestial Clock", layout="wide")

st.markdown(
    "<style>.stApp{background:#070d19;color:#f4e7c3}h1,h2,h3{color:#e6c27a!important;font-family:Georgia,serif}"
    ".card{background:#0d172a;border:1px solid #8a6d3b;border-radius:10px;padding:12px;text-align:center;margin-bottom:8px}"
    ".lbl{font-size:.8rem;color:#b8a378;text-transform:uppercase}.val{font-size:1.3rem;font-weight:bold;color:#f7d98c}</style>",
    unsafe_allow_html=True,
)

for k, v in [("m_node", 153), ("s_node", 1.0), ("s_run", True)]:
    if k not in st.session_state:
        st.session_state[k] = v


def tri(n):
    return n * (n + 1) // 2


def node_pos(nf):
    nc = max(1.0, min(153.0, nf))
    hr = next((h for h in range(1, 18) if nc <= tri(h)), 17)
    p, c = tri(hr - 1), tri(hr)
    return hr, (hr - 1) + (nc - p) / max(1, c - p)


def cube_chain(n):
    out, seen = [n], {n}
    while True:
        n = sum(int(d) ** 3 for d in str(n))
        out.append(n)
        if n in seen:
            return out
        seen.add(n)


st.title("THE 153 CELESTIAL CLOCK")
st.caption("17 HOURS OF THE UNBROKEN NET | JOHN 21:11 | MATTHEW 1:17 (3 x 14 = 42)")

mode = st.radio("Mode:", ["Manual Control", "Live Real-Time", "Fast-Forward Sim"], horizontal=True)

if mode == "Manual Control":
    b1, b2, b3, b4 = st.columns(4)
    if b1.button("Prev (-1)", use_container_width=True):
        st.session_state.m_node = 153 if st.session_state.m_node <= 1 else st.session_state.m_node - 1
    if b2.button("Next (+1)", use_container_width=True):
        st.session_state.m_node = 1 if st.session_state.m_node >= 153 else st.session_state.m_node + 1
    if b3.button("Mary (Gen 41)", use_container_width=True):
        st.session_state.m_node = 149
    if b4.button("153 Crown", use_container_width=True):
        st.session_state.m_node = 153
    st.session_state.m_node = st.slider("Move Hands (Node 1 to 153):", 1, 153, st.session_state.m_node)
    lit = st.session_state.m_node
    hr, h_pos = node_pos(float(lit))
    m_pos = ((lit % 9) / 9.0) * 17.0
    s_pos = ((lit % 17) / 17.0) * 17.0
    gen42 = max(1, min(42, int(np.ceil(lit / 153.0 * 42))))
elif mode == "Live Real-Time":
    c1, c2 = st.columns([1, 2])
    live_on = c1.toggle("Run Live Sweep", value=True)
    now = datetime.now()
    c2.info(f"Live Time: {now.strftime('%I:%M:%S %p')}")
    df = (now.hour * 3600 + now.minute * 60 + now.second + now.microsecond / 1e6) / 86400.0
    h_pos = df * 17.0
    m_pos = ((now.minute * 60 + now.second) / 3600.0) * 17.0
    s_pos = ((now.second + now.microsecond / 1e6) / 60.0) * 17.0
    hr = min(17, int(np.floor(h_pos)) + 1)
    lit = max(1, min(153, int(np.ceil(df * 153))))
    gen42 = max(1, min(42, int(np.ceil(df * 42))))
else:
    c1, c2, c3 = st.columns(3)
    if c1.button("Play / Pause", use_container_width=True):
        st.session_state.s_run = not st.session_state.s_run
    spd = c2.select_slider("Speed:", [0.5, 1.0, 2.0, 4.0, 8.0], value=1.5)
    if c3.button("Restart (1)", use_container_width=True):
        st.session_state.s_node = 1.0
    cs = st.session_state.s_node
    lit = int(np.floor(cs))
    hr, h_pos = node_pos(cs)
    m_pos = ((cs % 9.0) / 9.0) * 17.0
    s_pos = (cs % 1.0) * 17.0
    gen42 = max(1, min(42, int(np.ceil(cs / 153.0 * 42))))

o1, o2, o3, o4 = st.columns(4)
show_net = o1.checkbox("153 Net", True)
show_vp = o2.checkbox("Vesica Piscis", True)
show_42 = o3.checkbox("42 Lunar Ring", True)
hi_mary = o4.checkbox("Mary (14th)", True)


def draw_clock():
    fig = go.Figure()
    th = np.linspace(0, 2 * np.pi, 300)
    for r, col, w in [(1.06, "#8a6d3b", 2), (1.0, "#e6c27a", 3), (0.76, "#c9a45c", 2)]:
        fig.add_trace(go.Scatter(x=r * np.cos(th), y=r * np.sin(th), mode="lines", line=dict(color=col, width=w), hoverinfo="skip", showlegend=False))

    for i in range(153):
        a = np.pi / 2 - 2 * np.pi * i / 153
        ro = 1.055 if i % 9 == 0 else 1.03
        col = "#ffe494" if i + 1 <= lit else "#4a3c24"
        fig.add_trace(go.Scatter(x=[np.cos(a), ro * np.cos(a)], y=[np.sin(a), ro * np.sin(a)], mode="lines", line=dict(color=col, width=1.2), hoverinfo="skip", showlegend=False))

    if show_42:
        gx, gy, gc, gs, gt = [], [], [], [], []
        for g in range(1, 43):
            a = np.pi / 2 - 2 * np.pi * (g % 42) / 42
            gx.append(0.66 * np.cos(a))
            gy.append(0.66 * np.sin(a))
            if hi_mary and g == 41:
                gc.append("#ffdf73")
                gs.append(13)
                gt.append("Gen 41/42: MARY - 14th Bridge (ex hes)")
            elif g in (14, 28, 42):
                gc.append("#7dd3fc")
                gs.append(10)
                gt.append(f"Gen {g}/42 Pivot")
            else:
                gc.append("#d9b873" if g <= gen42 else "#364563")
                gs.append(7 if g <= gen42 else 5)
                gt.append(f"Gen {g}/42 (Cycle {(g-1)//14+1}, Step {(g-1)%14+1}/14)")
        fig.add_trace(go.Scatter(x=gx, y=gy, mode="markers", marker=dict(color=gc, size=gs), text=gt, hoverinfo="text", showlegend=False))

    if show_vp:
        for cx in (-0.18, 0.18):
            fig.add_trace(go.Scatter(x=cx + 0.36 * np.cos(th), y=0.36 * np.sin(th), mode="lines", line=dict(color="rgba(247,217,140,0.5)", width=1.6), hoverinfo="skip", showlegend=False))

    if show_net:
        ay, by = 0.56, -0.44
        ht = ay - by
        hb = ht / np.sqrt(3)
        rows, ax, ay_l, nc, ns, nt = [], [], [], [], [], []
        cnt = 1
        for r in range(17):
            f = r / 16.0
            y = ay - f * ht
            pts = []
            for c in range(r + 1):
                x = 0.0 if r == 0 else -f * hb + 2 * f * hb * (c / r)
                pts.append((x, y))
                ax.append(x)
                ay_l.append(y)
                nc.append("#7dd3fc" if cnt == lit else ("#fff2b2" if cnt < lit else "#2a3852"))
                ns.append(10 if cnt == lit else (6 if cnt < lit else 4))
                nt.append(f"Node {cnt}/153 (Row {r+1}, T_{r+1}={tri(r+1)})")
                cnt += 1
            rows.append(pts)
        ex, ey = [], []
        for r in range(16):
            for c in range(r + 1):
                p0, pl, pr = rows[r][c], rows[r + 1][c], rows[r + 1][c + 1]
                ex.extend([p0[0], pl[0], None, p0[0], pr[0], None, pl[0], pr[0], None])
                ey.extend([p0[1], pl[1], None, p0[1], pr[1], None, pl[1], pr[1], None])
        fig.add_trace(go.Scatter(x=ex, y=ey, mode="lines", line=dict(color="rgba(230,194,122,0.28)", width=1), hoverinfo="skip", showlegend=False))
        fig.add_trace(go.Scatter(x=ax, y=ay_l, mode="markers", marker=dict(color=nc, size=ns), text=nt, hoverinfo="text", showlegend=False))

    for h in range(1, 18):
        si = 0 if h == 17 else h
        a = np.pi / 2 - 2 * np.pi * si / 17
        ad = a + np.pi / 17
        fig.add_trace(go.Scatter(x=[0.76 * np.cos(ad), np.cos(ad)], y=[0.76 * np.sin(ad), np.sin(ad)], mode="lines", line=dict(color="#6e5730", width=1), hoverinfo="skip", showlegend=False))
        if h in (17, hr):
            fig.add_trace(go.Scatter(x=[0.88 * np.cos(a)], y=[0.88 * np.sin(a)], mode="markers", marker=dict(size=40, color="#1b2944", line=dict(color="#ffd97d" if h == 17 else "#7dd3fc", width=2)), hoverinfo="skip", showlegend=False))
        fig.add_annotation(x=0.88 * np.cos(a), y=0.88 * np.sin(a) + 0.02, text=f"<b>{h}</b>", showarrow=False, font=dict(size=15, color="#fff3b8"))
        fig.add_annotation(x=0.88 * np.cos(a), y=0.88 * np.sin(a) - 0.03, text=f"T<sub>{h}</sub>={tri(h)}", showarrow=False, font=dict(size=9, color="#ffd97d"))

    for pos, ln, wd, col in [(h_pos, 0.48, 4.5, "#f7d98c"), (m_pos, 0.68, 2.5, "#ffe9a8"), (s_pos, 0.73, 1.3, "#7dd3fc")]:
        a = np.pi / 2 - 2 * np.pi * (pos % 17.0) / 17.0
        fig.add_trace(go.Scatter(x=[-0.08 * np.cos(a), ln * np.cos(a)], y=[-0.08 * np.sin(a), ln * np.sin(a)], mode="lines", line=dict(color=col, width=wd), hoverinfo="skip", showlegend=False))

    fig.add_trace(go.Scatter(x=[0], y=[0], mode="markers", marker=dict(size=13, color="#f7d98c", line=dict(color="#070d19", width=2)), hoverinfo="skip", showlegend=False))
    fig.update_layout(paper_bgcolor="#070d19", plot_bgcolor="#070d19", height=700, margin=dict(l=5, r=5, t=5, b=5), xaxis=dict(range=[-1.15, 1.15], visible=False, scaleanchor="y", scaleratio=1), yaxis=dict(range=[-1.15, 1.15], visible=False))
    return fig


left, right = st.columns([1.6, 1.0])
with left:
    st.plotly_chart(draw_clock(), use_container_width=True, config={"displayModeBar": False})

with right:
    st.markdown(f"<div class='card'><div class='lbl'>Dial Position</div><div class='val'>Node {lit}/153 | Hour {hr} (T<sub>{hr}</sub>={tri(hr)})</div></div>", unsafe_allow_html=True)
    st.markdown(f"<div class='card'><div class='lbl'>Matthew 1:17 Orbit</div><div class='val'>Gen {gen42}/42 | Cycle {(gen42-1)//14+1}, Step {(gen42-1)%14+1}/14</div></div>", unsafe_allow_html=True)
    st.subheader("1. 17th Triangular Net (1:17 -> 153)")
    st.write(f"Illuminating **{lit} of 153** nodes inside Hour {hr} (`1 + 2 + ... + {hr} = {tri(hr)}`).")
    st.subheader("2. Mary as 14th Bridge (Matt 1:17)")
    st.write("Cycle III lists 13 men and shifts *egennesen* ('begat') to feminine singular *ex hes egennethe* ('of whom was born'), placing **Mary at Gen 41 (Step 14 of Cycle III)**.")
    st.subheader("3. Cubic Attractor (42 -> 153)")
    num = st.number_input("Test multiple of 3:", 3, 9999, 42, 3)
    st.code(" -> ".join(str(x) for x in cube_chain(int(num))))

if mode == "Live Real-Time" and live_on:
    time.sleep(0.5)
    st.rerun()
elif mode == "Fast-Forward Sim" and st.session_state.s_run:
    st.session_state.s_node = 1.0 if st.session_state.s_node + spd > 153.0 else st.session_state.s_node + spd
    time.sleep(0.25)
    st.rerun()
