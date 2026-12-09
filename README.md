# 🕰️ The 153 Celestial Clock

An interactive sacred-geometry horology and biblical-numerology web application built with **Python**, **Streamlit**, and **Plotly**.

The clock unifies the **17th triangular net of John 21:11 ($T_{17} = 153$)**, the **three 14-generation lunar cycles of Matthew 1:17 ($3 \times 14 = 42$)**, **Mary's role as the 14th generative bridge**, and the **cubic-digit attractor basin ($42 \rightarrow 153$)** into a single live celestial timepiece.

---

## ✨ Core Architectural Layers

1. **The 17-Hour Triangular Dial (`John 21:11` & `Matthew 1:17`)**
   * Replaces a standard 12-hour face with **17 celestial hours**, placing **Hour 17 ($T_{17} = 153$)** at the 12 o'clock apex.
   * Each hour node displays its corresponding triangular accumulation ($T_1 = 1$ through $T_{17} = 153$), illustrating how $1 + 2 + 3 + \dots + 17 = 153$.
   * Surrounded by a **153-tick outer graduation bezel**.

2. **The 153-Node Unbroken Net & Vesica Piscis**
   * Plots an equilateral triangular lattice of **153 individual nodes** arranged in 17 rows inside overlapping **Vesica Piscis** geometry.
   * Dynamically illuminates rows $1$ through $n$ as the clock advances or as you scrub through individual hour steps.

3. **The 42-Generation / 14-Day Lunar Orbit (`Matthew 1:17`)**
   * Embeds an inner **42-node orbit** representing three 14-day lunar half-cycles ($3 \times 14 = 42$) and the gematria of **David** ($\text{דוד} = 4 + 6 + 4 = 14$).
   * Highlights **Node 41 (Step 14 of Cycle III)** for **Mary**, reflecting the grammatical shift in Matthew 1:16 where the 39-time active masculine verb *egennēsen* ("begat") stops at Joseph and transitions to the feminine singular passive *ex hēs egennēthē* ("of whom was born") through Mary.

4. **The Cubic Attractor Basin Simulator (`42 → 153`)**
   * Interactive calculator demonstrating how **42**—and any positive multiple of 3—collapses into **153** by repeatedly summing the cubes of its digits:
     $$4^3 + 2^3 = 72 \longrightarrow 7^3 + 2^3 = 351 \longrightarrow 3^3 + 5^3 + 1^3 = \mathbf{153}$$
   * Locks permanently at the narcissistic fixed point $1^3 + 5^3 + 3^3 = 153$.

---

## 📂 Repository Structure

```text
├── app.py              # Main Streamlit + Plotly interactive clock application
├── requirements.txt    # Python package dependencies
└── README.md           # Project documentation
