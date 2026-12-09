import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="153 Biblical Pattern Engine", layout="wide")

st.markdown(
    "<style>.stApp{background:#050811;color:#f3e6c8}"
    "#MainMenu,footer,header{visibility:hidden}"
    ".block-container{padding-top:0.5rem;padding-bottom:0.5rem;max-width:960px}</style>",
    unsafe_allow_html=True,
)

HTML_ENGINE = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  body {
    margin: 0; padding: 8px 6px 16px 6px; background: #050811; color: #f3e6c8;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    display: flex; flex-direction: column; align-items: center;
  }
  .header { text-align: center; margin-bottom: 10px; }
  .title {
    font-family: Georgia, "Times New Roman", serif; font-size: 20px; font-weight: 700;
    letter-spacing: 2px; color: #edd08c; text-transform: uppercase;
  }
  .subtitle {
    font-size: 11px; letter-spacing: 1.4px; color: #8c9bb8;
    text-transform: uppercase; margin-top: 3px;
  }
  .toolbar {
    display: flex; flex-wrap: wrap; gap: 6px; justify-content: center;
    width: 100%; max-width: 780px; margin-bottom: 10px;
  }
  button {
    background: linear-gradient(180deg, #13203b 0%, #0b1324 100%);
    color: #ebd094; border: 1px solid #6e562d; border-radius: 6px;
    padding: 7px 12px; font-size: 11.5px; font-weight: 600; letter-spacing: 0.4px;
    cursor: pointer; touch-action: manipulation; transition: all 0.15s ease;
    box-shadow: 0 2px 6px rgba(0,0,0,0.45);
  }
  button:hover { border-color: #d4af61; color: #fff4d4; }
  button.active {
    background: linear-gradient(180deg, #e0be72 0%, #a8833c 100%);
    color: #070c17; border-color: #f7df9e;
  }
  .telemetry {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(185px, 1fr));
    gap: 8px; width: 100%; max-width: 780px; margin-bottom: 10px;
  }
  .panel {
    background: linear-gradient(180deg, rgba(16,27,48,0.92) 0%, rgba(9,16,30,0.96) 100%);
    border: 1px solid rgba(196, 158, 86, 0.38); border-radius: 8px;
    padding: 9px 12px; text-align: center;
    box-shadow: inset 0 1px 0 rgba(255,235,180,0.08), 0 4px 12px rgba(0,0,0,0.4);
  }
  .pk { font-size: 9.5px; color: #9aa8c4; text-transform: uppercase; letter-spacing: 1.2px; }
  .pv {
    font-family: Georgia, serif; font-size: 14.5px; color: #fae09e;
    font-weight: 700; margin-top: 3px;
  }
  .ps { font-size: 11px; color: #7dd3fc; margin-top: 2px; opacity: 0.9; }
  .stage {
    width: 100%; max-width: 740px; border-radius: 14px;
    background: radial-gradient(circle at 50% 42%, #0e1930 0%, #060b16 78%);
    border: 1px solid rgba(196, 158, 86, 0.28);
    box-shadow: 0 16px 40px rgba(0,0,0,0.7), inset 0 0 40px rgba(0,0,0,0.5);
    padding: 6px;
  }
  canvas {
    width: 100%; height: auto; aspect-ratio: 920 / 1060;
    touch-action: none; cursor: grab; display: block;
  }
  canvas:active { cursor: grabbing; }
</style>
</head>
<body>
  <div class="header">
    <div class="title">153 // Three-Stroke Biblical Pattern Engine</div>
    <div class="subtitle">Matthew 1:17 (3 &times; 14 = 42) &bull; Mary (14th Bridge) &bull; John 21:11 (T17 = 153)</div>
  </div>

  <div class="toolbar">
    <button id="bDrag" class="active" onclick="setMode('drag')">Manual Crank</button>
    <button id="bDrive" onclick="setMode('drive')">Run Engine</button>
    <button onclick="smoothJump(14)">Stroke I: David (14)</button>
    <button onclick="smoothJump(28)">Stroke II: Exile (28)</button>
    <button onclick="smoothJump(41)">Valve: Mary (41)</button>
    <button onclick="smoothJump(42)">42 &rarr; 153 Lock</button>
  </div>

  <div class="telemetry">
    <div class="panel">
      <div class="pk">Intake Drive (Matt 1:17)</div>
      <div class="pv" id="outGen">41. MARY (14th Bridge)</div>
      <div class="ps" id="outCycle">Stroke 3 of 3 &bull; Step 14 of 14</div>
    </div>
    <div class="panel">
      <div class="pk">Transmission (John 21:11)</div>
      <div class="pv" id="outNet">149 / 153 Nodes Woven</div>
      <div class="ps" id="outRow">Row 17 &bull; T17 = 153</div>
    </div>
    <div class="panel">
      <div class="pk">Cubic Governor Attractor</div>
      <div class="pv" id="outCube">42 &rarr; 72 &rarr; 351 &rarr; 153</div>
      <div class="ps" id="outScript">ex hes egennethe (Fem. Sg.)</div>
    </div>
  </div>

  <div class="stage">
    <canvas id="engine"></canvas>
  </div>

<script>
const canvas = document.getElementById('engine');
const ctx = canvas.getContext('2d');
const W = 920, H = 1060, CX = 460, CY = 440;

function resizeCanvas() {
  const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
  canvas.width = W * dpr;
  canvas.height = H * dpr;
  ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
}
resizeCanvas();
window.addEventListener('resize', resizeCanvas);

const NAMES_42 = [
  "1. Abraham", "2. Isaac", "3. Jacob", "4. Judah", "5. Perez", "6. Hezron", "7. Ram",
  "8. Amminadab", "9. Nahshon", "10. Salmon", "11. Boaz", "12. Obed", "13. Jesse", "14. DAVID (14)",
  "15. Solomon", "16. Rehoboam", "17. Abijah", "18. Asa", "19. Jehoshaphat", "20. Joram", "21. Uzziah",
  "22. Jotham", "23. Ahaz", "24. Hezekiah", "25. Manasseh", "26. Amon", "27. Josiah", "28. EXILE / JECONIAH",
  "29. Shealtiel", "30. Zerubbabel", "31. Abiud", "32. Eliakim", "33. Azor", "34. Zadok", "35. Achim",
  "36. Eliud", "37. Eleazar", "38. Matthan", "39. Jacob", "40. Joseph (egennesen stops)",
  "41. MARY (14th Bridge)", "42. JESUS CHRIST (Fullness)"
];

let mode = 'drag';
let progress = 40.5 / 42.0;
let velocity = 0.0;
let targetProgress = null;
let dragging = false;
let lastAng = null;

function tri(n) { return (n * (n + 1)) / 2; }

function cubeChain(n) {
  let arr = [n], seen = new Set([n]);
  while (true) {
    let s = 0;
    for (let ch of String(n)) s += Math.pow(parseInt(ch, 10), 3);
    arr.push(s);
    if (seen.has(s)) break;
    seen.add(s); n = s;
  }
  return arr.join(' -> ');
}

function setMode(m) {
  mode = m;
  targetProgress = null;
  if (m === 'drag') velocity = 0;
  document.getElementById('bDrag').className = m === 'drag' ? 'active' : '';
  document.getElementById('bDrive').className = m === 'drive' ? 'active' : '';
}

function smoothJump(g) {
  setMode('drag');
  velocity = 0;
  targetProgress = (g - 0.5) / 42.0;
  if (targetProgress <= 0) targetProgress = 0.002;
}

function pointerAng(e) {
  const r = canvas.getBoundingClientRect();
  const cx = e.touches ? e.touches[0].clientX : e.clientX;
  const cy = e.touches ? e.touches[0].clientY : e.clientY;
  const px = (cx - r.left) * (W / r.width);
  const py = (cy - r.top) * (H / r.height);
  return Math.atan2(py - CY, px - CX);
}

canvas.addEventListener('mousedown', e => {
  setMode('drag'); dragging = true; velocity = 0; lastAng = pointerAng(e);
});
window.addEventListener('mousemove', e => {
  if (!dragging) return;
  const a = pointerAng(e);
  let d = a - lastAng;
  if (d > Math.PI) d -= Math.PI * 2;
  if (d < -Math.PI) d += Math.PI * 2;
  lastAng = a;
  const step = d / (Math.PI * 2);
  velocity = step * 0.65;
  progress = (progress + step) % 1.0;
  if (progress <= 0) progress += 1.0;
});
window.addEventListener('mouseup', () => { dragging = false; });

canvas.addEventListener('touchstart', e => {
  setMode('drag'); dragging = true; velocity = 0; lastAng = pointerAng(e);
}, { passive: false });
window.addEventListener('touchmove', e => {
  if (!dragging) return;
  e.preventDefault();
  const a = pointerAng(e);
  let d = a - lastAng;
  if (d > Math.PI) d -= Math.PI * 2;
  if (d < -Math.PI) d += Math.PI * 2;
  lastAng = a;
  const step = d / (Math.PI * 2);
  velocity = step * 0.65;
  progress = (progress + step) % 1.0;
  if (progress <= 0) progress += 1.0;
}, { passive: false });
window.addEventListener('touchend', () => { dragging = false; });

function drawMachinedGear(gx, gy, radius, innerHole, teeth, toothDepth, rotAng, rimCol, bodyDark, bodyLight) {
  ctx.save();
  ctx.beginPath();
  const step = (Math.PI * 2) / teeth;
  for (let i = 0; i < teeth; i++) {
    const a0 = rotAng + i * step;
    const a1 = a0 + step * 0.22;
    const a2 = a0 + step * 0.52;
    const a3 = a0 + step * 0.74;
    const rIn = radius - toothDepth;
    const rOut = radius + toothDepth;
    if (i === 0) ctx.moveTo(gx + rIn * Math.cos(a0), gy + rIn * Math.sin(a0));
    else ctx.lineTo(gx + rIn * Math.cos(a0), gy + rIn * Math.sin(a0));
    ctx.lineTo(gx + rOut * Math.cos(a1), gy + rOut * Math.sin(a1));
    ctx.lineTo(gx + rOut * Math.cos(a2), gy + rOut * Math.sin(a2));
    ctx.lineTo(gx + rIn * Math.cos(a3), gy + rIn * Math.sin(a3));
  }
  ctx.closePath();

  if (innerHole > 0) {
    ctx.moveTo(gx + innerHole, gy);
    ctx.arc(gx, gy, innerHole, 0, Math.PI * 2, true);
  }

  const grad = ctx.createRadialGradient(gx - radius * 0.25, gy - radius * 0.25, radius * 0.1, gx, gy, radius + toothDepth);
  grad.addColorStop(0, bodyLight);
  grad.addColorStop(1, bodyDark);
  ctx.fillStyle = grad;
  ctx.fill();

  ctx.strokeStyle = rimCol;
  ctx.lineWidth = 1.8;
  ctx.stroke();
  ctx.restore();
}

function drawPistonBank(bankX, title, strokeIdx, activeStroke, localPhase, isMaryValve) {
  const topY = 858, botY = 1012, travel = 64;
  const strokeNorm = activeStroke > strokeIdx ? 1.0 : (activeStroke < strokeIdx ? 0.0 : localPhase);
  const pistonY = botY - 22 - strokeNorm * travel;

  // Connecting Rod behind cylinder
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(bankX, pistonY);
  ctx.lineTo(CX + (strokeIdx - 2) * 52, CY + 292);
  ctx.strokeStyle = activeStroke === strokeIdx ? '#e6c27a' : '#2e3c57';
  ctx.lineWidth = 5.5;
  ctx.lineCap = 'round';
  ctx.stroke();
  ctx.restore();

  // Machined Cylinder Housing
  const cylGrad = ctx.createLinearGradient(bankX - 42, topY, bankX + 42, topY);
  cylGrad.addColorStop(0, '#091120');
  cylGrad.addColorStop(0.5, '#13203b');
  cylGrad.addColorStop(1, '#091120');

  ctx.fillStyle = cylGrad;
  ctx.strokeStyle = activeStroke === strokeIdx ? '#e8c67d' : '#3c4b69';
  ctx.lineWidth = activeStroke === strokeIdx ? 2 : 1.3;
  ctx.beginPath();
  ctx.roundRect(bankX - 42, topY, 84, botY - topY, 7);
  ctx.fill(); ctx.stroke();

  // Compression Chamber Glow
  const fillH = strokeNorm * travel;
  const glowGrad = ctx.createLinearGradient(0, botY - 18 - fillH, 0, botY - 18);
  if (isMaryValve) {
    glowGrad.addColorStop(0, 'rgba(255, 223, 115, 0.55)');
    glowGrad.addColorStop(1, 'rgba(255, 180, 60, 0.15)');
  } else {
    glowGrad.addColorStop(0, 'rgba(125, 211, 252, 0.42)');
    glowGrad.addColorStop(1, 'rgba(56, 139, 210, 0.10)');
  }
  ctx.fillStyle = glowGrad;
  ctx.fillRect(bankX - 38, botY - 18 - fillH, 76, fillH);

  // Brass Piston Head
  const headGrad = ctx.createLinearGradient(bankX - 36, pistonY - 9, bankX + 36, pistonY + 7);
  headGrad.addColorStop(0, isMaryValve ? '#ffe999' : '#c9a45c');
  headGrad.addColorStop(1, isMaryValve ? '#b88928' : '#6e5423');
  ctx.fillStyle = headGrad;
  ctx.fillRect(bankX - 36, pistonY - 9, 72, 15);

  // Labels
  ctx.fillStyle = activeStroke === strokeIdx ? '#fae09e' : '#9aa8c4';
  ctx.font = 'bold 10.5px -apple-system, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText(title, bankX, topY - 10);

  const stepCount = activeStroke > strokeIdx ? 14 : (activeStroke < strokeIdx ? 0 : Math.ceil(localPhase * 14));
  ctx.fillStyle = isMaryValve ? '#ffdf73' : '#7dd3fc';
  ctx.font = '600 10.5px -apple-system, sans-serif';
  ctx.fillText(isMaryValve ? '13 + MARY = 14' : `${stepCount} / 14 STEPS`, bankX, botY + 17);
}

function render() {
  if (mode === 'drive') {
    progress += 0.0012;
    if (progress > 1.0) progress -= 1.0;
  } else if (targetProgress !== null) {
    let diff = targetProgress - progress;
    if (diff > 0.5) diff -= 1.0;
    if (diff < -0.5) diff += 1.0;
    if (Math.abs(diff) < 0.0008) {
      progress = targetProgress;
      targetProgress = null;
    } else {
      progress = (progress + diff * 0.14) % 1.0;
      if (progress <= 0) progress += 1.0;
    }
  } else if (!dragging && Math.abs(velocity) > 0.00005) {
    progress = (progress + velocity) % 1.0;
    if (progress <= 0) progress += 1.0;
    velocity *= 0.92;
  } else if (!dragging) {
    // Gentle magnetic detent settle onto nearest generation tooth
    const nearest = (Math.round(progress * 42 - 0.5) + 0.5) / 42;
    progress += (nearest - progress) * 0.08;
  }

  const genIdx = Math.max(1, Math.min(42, Math.ceil(progress * 42)));
  const nodesLit = Math.max(1, Math.min(153, Math.round(progress * 153)));
  let activeRow = 17;
  for (let r = 1; r <= 17; r++) {
    if (nodesLit <= tri(r)) { activeRow = r; break; }
  }
  const cyc = Math.floor((genIdx - 1) / 14) + 1;
  const stp = ((genIdx - 1) % 14) + 1;
  const localPhase = ((progress * 42) % 14) / 14.0 || (stp === 14 ? 1.0 : 0.0);

  document.getElementById('outGen').innerText = NAMES_42[genIdx - 1];
  document.getElementById('outCycle').innerText = `Stroke ${cyc} of 3 \u2022 Step ${stp} of 14`;
  document.getElementById('outNet').innerText = `${nodesLit} / 153 Nodes Woven`;
  document.getElementById('outRow').innerText = `Row ${activeRow} of 17 \u2022 T${activeRow} = ${tri(activeRow)}`;

  const mult3 = genIdx * 3;
  document.getElementById('outCube').innerText = genIdx === 42 ? "42 -> 72 -> 351 -> 153" : cubeChain(mult3);
  document.getElementById('outScript').innerText =
    genIdx === 41 ? "Matt 1:16: ex hes egennethe (Mary = 14th)" :
    genIdx === 42 ? "Matt 1:17 (3x14=42) -> John 21:11 (153)" :
    "Matt 1:2-16a: active egennesen ('begat')";

  ctx.clearRect(0, 0, W, H);

  const outerRot = -Math.PI / 2 - ((progress * 42 - 0.5) / 42) * Math.PI * 2;
  const innerRot = -Math.PI / 2 + (progress * Math.PI * 2 * (42 / 17));
  const govRot = progress * Math.PI * 2 * 3;

  // Outer Chassis Ring & Vernier Tick Bezel
  ctx.beginPath();
  ctx.arc(CX, CY, 422, 0, Math.PI * 2);
  ctx.strokeStyle = 'rgba(212, 175, 97, 0.25)';
  ctx.lineWidth = 1.5;
  ctx.stroke();

  for (let i = 0; i < 153; i++) {
    const a = -Math.PI / 2 + (i / 153) * Math.PI * 2;
    const r0 = 414, r1 = i % 9 === 0 ? 424 : 419;
    ctx.beginPath();
    ctx.moveTo(CX + r0 * Math.cos(a), CY + r0 * Math.sin(a));
    ctx.lineTo(CX + r1 * Math.cos(a), CY + r1 * Math.sin(a));
    ctx.strokeStyle = (i + 1) <= nodesLit ? 'rgba(255, 224, 148, 0.7)' : 'rgba(110, 130, 166, 0.22)';
    ctx.lineWidth = i % 9 === 0 ? 1.8 : 1;
    ctx.stroke();
  }

  // Top Alignment Gate
  ctx.save();
  ctx.shadowColor = '#ffd97d';
  ctx.shadowBlur = 10;
  ctx.beginPath();
  ctx.moveTo(CX, 16); ctx.lineTo(CX - 12, 36); ctx.lineTo(CX + 12, 36); ctx.closePath();
  ctx.fillStyle = '#fae09e';
  ctx.fill();
  ctx.restore();

  // 1. OUTER 42-TOOTH MACHINED BRASS RING
  drawMachinedGear(CX, CY, 392, 308, 42, 8, outerRot, '#d4af61', '#0b1426', '#1c2d4f');

  const cycleCols = ['#7dd3fc', '#c084fc', '#ffd97d'];
  for (let c = 0; c < 3; c++) {
    const aStart = outerRot + (c * 14 / 42) * Math.PI * 2 + 0.015;
    const aEnd = outerRot + ((c + 1) * 14 / 42) * Math.PI * 2 - 0.015;
    ctx.beginPath();
    ctx.arc(CX, CY, 370, aStart, aEnd);
    ctx.strokeStyle = cycleCols[c];
    ctx.lineWidth = 3.5;
    ctx.stroke();
  }

  for (let g = 1; g <= 42; g++) {
    const a = outerRot + ((g - 1) / 42) * Math.PI * 2;
    const nx = CX + 345 * Math.cos(a);
    const ny = CY + 345 * Math.sin(a);

    ctx.beginPath();
    ctx.moveTo(CX + 312 * Math.cos(a), CY + 312 * Math.sin(a));
    ctx.lineTo(CX + 380 * Math.cos(a), CY + 380 * Math.sin(a));
    ctx.strokeStyle = g === genIdx ? '#ffd97d' : 'rgba(212, 175, 97, 0.16)';
    ctx.lineWidth = g === genIdx ? 2.5 : 1;
    ctx.stroke();

    ctx.save();
    if (g === genIdx || g === 41) {
      ctx.shadowColor = g === 41 ? '#ffdf73' : '#7dd3fc';
      ctx.shadowBlur = 12;
    }
    ctx.beginPath();
    let rad = g === genIdx ? 10.5 : (g === 41 ? 9 : (g % 14 === 0 ? 7.5 : 4.5));
    let col = g === 41 ? '#ffdf73' : (g % 14 === 0 ? '#7dd3fc' : (g <= genIdx ? '#e6c27a' : '#2c3b57'));
    ctx.arc(nx, ny, rad, 0, Math.PI * 2);
    ctx.fillStyle = col;
    ctx.fill();
    ctx.restore();

    if (g === genIdx || g === 14 || g === 28 || g === 41 || g === 42) {
      ctx.save();
      ctx.translate(CX + 322 * Math.cos(a), CY + 322 * Math.sin(a));
      ctx.rotate(a + Math.PI / 2);
      ctx.fillStyle = g === 41 ? '#ffdf73' : '#f3e6c8';
      ctx.font = 'bold 10.5px Georgia';
      ctx.textAlign = 'center';
      ctx.fillText(g === 41 ? 'MARY' : String(g), 0, 0);
      ctx.restore();
    }
  }

  // 2. COUNTER-ROTATING 17-TOOTH TRANSMISSION GEAR
  drawMachinedGear(CX, CY, 290, 232, 17, 7.5, innerRot, '#7dd3fc', '#08101f', '#132645');

  for (let r = 1; r <= 17; r++) {
    const a = innerRot + ((r - 1) / 17) * Math.PI * 2;
    const rx = CX + 262 * Math.cos(a);
    const ry = CY + 262 * Math.sin(a);
    ctx.beginPath();
    ctx.arc(rx, ry, r === activeRow ? 9.5 : 6, 0, Math.PI * 2);
    ctx.fillStyle = r <= activeRow ? '#38bdf8' : '#1b2840';
    ctx.fill();

    ctx.fillStyle = r <= activeRow ? '#050811' : '#7b8fb2';
    ctx.font = 'bold 9.5px -apple-system, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(String(r), rx, ry);
  }

  // 3. VESICA PISCIS LENS
  const vpShift = 62 + Math.sin(progress * Math.PI * 2) * 8;
  [-vpShift, vpShift].forEach(dx => {
    ctx.beginPath();
    ctx.arc(CX + dx, CY, 140, 0, Math.PI * 2);
    ctx.strokeStyle = 'rgba(250, 224, 158, 0.32)';
    ctx.lineWidth = 1.6;
    ctx.stroke();
  });

  // 4. CENTRAL 153-NODE TRIANGULAR NET
  const apexY = CY - 180, baseY = CY + 150, triH = baseY - apexY;
  const halfB = triH / Math.sqrt(3);
  const rows = [];
  for (let r = 0; r < 17; r++) {
    const f = r / 16;
    const y = apexY + f * triH;
    const pts = [];
    for (let c = 0; c <= r; c++) {
      const x = r === 0 ? CX : CX - f * halfB + 2 * f * halfB * (c / r);
      pts.push([x, y]);
    }
    rows.push(pts);
  }

  for (let r = 0; r < 16; r++) {
    for (let c = 0; c <= r; c++) {
      const [x0, y0] = rows[r][c];
      const [xl, yl] = rows[r + 1][c];
      const [xr, yr] = rows[r + 1][c + 1];
      const rowStart = tri(r) + 1;
      ctx.strokeStyle = rowStart <= nodesLit ? 'rgba(250, 224, 158, 0.42)' : 'rgba(110, 130, 166, 0.12)';
      ctx.lineWidth = rowStart <= nodesLit ? 1.25 : 0.75;
      ctx.beginPath();
      ctx.moveTo(x0, y0); ctx.lineTo(xl, yl);
      ctx.moveTo(x0, y0); ctx.lineTo(xr, yr);
      ctx.moveTo(xl, yl); ctx.lineTo(xr, yr);
      ctx.stroke();
    }
  }

  let cnt = 1;
  for (let r = 0; r < 17; r++) {
    for (let c = 0; c <= r; c++) {
      const [x, y] = rows[r][c];
      const isHead = cnt === nodesLit;
      ctx.save();
      if (isHead) {
        ctx.shadowColor = '#7dd3fc';
        ctx.shadowBlur = 12;
      }
      ctx.beginPath();
      ctx.arc(x, y, isHead ? 7 : (cnt < nodesLit ? 4 : 2.5), 0, Math.PI * 2);
      ctx.fillStyle = isHead ? '#7dd3fc' : (cnt < nodesLit ? '#fae09e' : '#24324d');
      ctx.fill();
      ctx.restore();
      cnt++;
    }
  }

  ctx.fillStyle = '#edd08c';
  ctx.font = 'bold 13px Georgia';
  ctx.textAlign = 'center';
  ctx.fillText(`NET: ${nodesLit} / 153   \u2022   GEN: ${genIdx} / 42`, CX, CY + 188);

  // 5. LOWER DRIVETRAIN: THREE PISTONS + CUBIC GOVERNOR
  drawPistonBank(150, 'STROKE I: ABRAHAM->DAVID', 1, cyc, localPhase, false);
  drawPistonBank(320, 'STROKE II: DAVID->EXILE', 2, cyc, localPhase, false);
  drawPistonBank(490, 'STROKE III: EXILE->CHRIST', 3, cyc, localPhase, genIdx >= 41);

  const gx = 735, gy = 935;
  ctx.beginPath();
  ctx.moveTo(CX + 255, CY + 292);
  ctx.lineTo(gx, gy);
  ctx.strokeStyle = '#6e562d';
  ctx.lineWidth = 4.5;
  ctx.stroke();

  drawMachinedGear(gx, gy, 72, 0, 15, 6.5, govRot, '#e8c67d', '#0b1426', '#1c2d4f');
  ctx.beginPath();
  ctx.arc(gx, gy, 54, 0, Math.PI * 2);
  ctx.strokeStyle = 'rgba(125, 211, 252, 0.35)';
  ctx.lineWidth = 1.2;
  ctx.stroke();

  ctx.fillStyle = '#9aa8c4';
  ctx.font = 'bold 10.5px -apple-system, sans-serif';
  ctx.textAlign = 'center';
  ctx.fillText('CUBIC GOVERNOR', gx, gy - 90);
  ctx.fillStyle = '#fae09e';
  ctx.font = 'bold 14.5px Georgia';
  ctx.fillText('42 -> 153', gx, gy - 3);
  ctx.fillStyle = '#7dd3fc';
  ctx.font = '10.5px -apple-system, sans-serif';
  ctx.fillText('1\u00B3 + 5\u00B3 + 3\u00B3', gx, gy + 15);

  requestAnimationFrame(render);
}
requestAnimationFrame(render);
</script>
</body>
</html>
"""

components.html(HTML_ENGINE, height=960, scrolling=False)
