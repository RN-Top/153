import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="153 Biblical Pattern Engine", layout="wide")

st.markdown(
    "<style>.stApp{background:#060b14;color:#f4e7c3}"
    "h1{color:#e6c27a!important;font-family:Georgia,serif;margin-bottom:0}"
    ".block-container{padding-top:0.7rem;padding-bottom:0.7rem}</style>",
    unsafe_allow_html=True,
)

st.title("153 // THREE-STROKE BIBLICAL PATTERN ENGINE")
st.caption("GRAB & CRANK ANY GEAR TO DRIVE THE 3x14 PISTONS, MARY VALVE (GEN 41), 153 NET & CUBIC GOVERNOR")

HTML_ENGINE = """
<!DOCTYPE html>
<html>
<head>
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no">
<style>
  * { box-sizing: border-box; user-select: none; -webkit-user-select: none; }
  body {
    margin: 0; padding: 0; background: #060b14; color: #f4e7c3;
    font-family: Georgia, serif; display: flex; flex-direction: column; align-items: center;
  }
  .bar {
    display: flex; flex-wrap: wrap; gap: 6px; justify-content: center;
    width: 100%; max-width: 780px; margin: 6px 0 8px 0;
  }
  button {
    background: #101c33; color: #f7d98c; border: 1px solid #8a6d3b;
    border-radius: 7px; padding: 7px 11px; font-family: Georgia, serif;
    font-size: 12px; cursor: pointer; touch-action: manipulation;
  }
  button.active { background: #8a6d3b; color: #060b14; font-weight: bold; }
  .grid {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 8px; width: 100%; max-width: 780px; margin-bottom: 8px;
  }
  .box {
    background: #0c1526; border: 1px solid #6e5730; border-radius: 8px;
    padding: 8px 10px; text-align: center;
  }
  .k { font-size: 10px; color: #b8a378; text-transform: uppercase; letter-spacing: 1px; }
  .v { font-size: 14px; color: #ffd97d; font-weight: bold; margin-top: 3px; }
  .sub { font-size: 11px; color: #9eb0cf; margin-top: 2px; }
  canvas {
    width: 100%; max-width: 720px; height: auto; aspect-ratio: 920 / 1060;
    touch-action: none; cursor: grab; display: block;
  }
  canvas:active { cursor: grabbing; }
</style>
</head>
<body>
  <div class="bar">
    <button id="bDrag" class="active" onclick="setMode('drag')">Manual Crank</button>
    <button id="bDrive" onclick="setMode('drive')">Run Engine</button>
    <button onclick="jumpGen(14)">Stroke 1: David (14)</button>
    <button onclick="jumpGen(28)">Stroke 2: Exile (28)</button>
    <button onclick="jumpGen(41)">Valve: Mary (41)</button>
    <button onclick="jumpGen(42)">42 -> 153 Lock</button>
  </div>

  <div class="grid">
    <div class="box">
      <div class="k">Intake Drive (Matt 1:17)</div>
      <div class="v" id="outGen">41. MARY (14th Bridge)</div>
      <div class="sub" id="outCycle">Stroke 3 of 3 | Step 14 of 14</div>
    </div>
    <div class="box">
      <div class="k">Transmission (John 21:11)</div>
      <div class="v" id="outNet">149 / 153 Nodes Woven</div>
      <div class="sub" id="outRow">Row 17 (T17 = 153)</div>
    </div>
    <div class="box">
      <div class="k">Cubic Governor Output</div>
      <div class="v" id="outCube">42 -> 72 -> 351 -> 153</div>
      <div class="sub" id="outScript">ex hes egennethe (Fem. Sg.)</div>
    </div>
  </div>

  <canvas id="engine" width="920" height="1060"></canvas>

<script>
const canvas = document.getElementById('engine');
const ctx = canvas.getContext('2d');
const W = 920, H = 1060, CX = 460, CY = 440;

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
let progress = 40.2 / 42.0;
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
  document.getElementById('bDrag').className = m === 'drag' ? 'active' : '';
  document.getElementById('bDrive').className = m === 'drive' ? 'active' : '';
}

function jumpGen(g) {
  setMode('drag');
  progress = (g - 0.15) / 42.0;
}

function pointerAng(e) {
  const r = canvas.getBoundingClientRect();
  const cx = e.touches ? e.touches[0].clientX : e.clientX;
  const cy = e.touches ? e.touches[0].clientY : e.clientY;
  const scaleY = H / r.height;
  const scaleX = W / r.width;
  const px = (cx - r.left) * scaleX;
  const py = (cy - r.top) * scaleY;
  return Math.atan2(py - CY, px - CX);
}

canvas.addEventListener('mousedown', e => { setMode('drag'); dragging = true; lastAng = pointerAng(e); });
window.addEventListener('mousemove', e => {
  if (!dragging) return;
  const a = pointerAng(e);
  let d = a - lastAng;
  if (d > Math.PI) d -= Math.PI * 2;
  if (d < -Math.PI) d += Math.PI * 2;
  lastAng = a;
  progress = (progress + d / (Math.PI * 2)) % 1.0;
  if (progress <= 0) progress += 1.0;
});
window.addEventListener('mouseup', () => { dragging = false; });

canvas.addEventListener('touchstart', e => { setMode('drag'); dragging = true; lastAng = pointerAng(e); }, { passive: false });
window.addEventListener('touchmove', e => {
  if (!dragging) return;
  e.preventDefault();
  const a = pointerAng(e);
  let d = a - lastAng;
  if (d > Math.PI) d -= Math.PI * 2;
  if (d < -Math.PI) d += Math.PI * 2;
  lastAng = a;
  progress = (progress + d / (Math.PI * 2)) % 1.0;
  if (progress <= 0) progress += 1.0;
}, { passive: false });
window.addEventListener('touchend', () => { dragging = false; });

function drawGear(gx, gy, radius, teeth, toothDepth, rotAng, strokeCol, fillCol) {
  ctx.beginPath();
  const step = (Math.PI * 2) / teeth;
  for (let i = 0; i < teeth; i++) {
    const a0 = rotAng + i * step;
    const a1 = a0 + step * 0.25;
    const a2 = a0 + step * 0.50;
    const a3 = a0 + step * 0.75;
    const rIn = radius - toothDepth;
    const rOut = radius + toothDepth;
    if (i === 0) ctx.moveTo(gx + rIn * Math.cos(a0), gy + rIn * Math.sin(a0));
    else ctx.lineTo(gx + rIn * Math.cos(a0), gy + rIn * Math.sin(a0));
    ctx.lineTo(gx + rOut * Math.cos(a1), gy + rOut * Math.sin(a1));
    ctx.lineTo(gx + rOut * Math.cos(a2), gy + rOut * Math.sin(a2));
    ctx.lineTo(gx + rIn * Math.cos(a3), gy + rIn * Math.sin(a3));
  }
  ctx.closePath();
  if (fillCol) { ctx.fillStyle = fillCol; ctx.fill(); }
  ctx.strokeStyle = strokeCol; ctx.lineWidth = 2; ctx.stroke();
}

function drawPistonBank(bankX, title, strokeIdx, activeStroke, localPhase, isMaryValve) {
  const topY = 860, botY = 1015, travel = 65;
  const strokeNorm = activeStroke > strokeIdx ? 1.0 : (activeStroke < strokeIdx ? 0.0 : localPhase);
  const pistonY = botY - 22 - strokeNorm * travel;

  // Cylinder housing
  ctx.fillStyle = '#0b1424';
  ctx.strokeStyle = activeStroke === strokeIdx ? '#ffd97d' : '#4d3e24';
  ctx.lineWidth = activeStroke === strokeIdx ? 2.5 : 1.5;
  ctx.beginPath();
  ctx.roundRect(bankX - 42, topY, 84, botY - topY, 8);
  ctx.fill(); ctx.stroke();

  // Compression chamber glow
  const fillH = strokeNorm * travel;
  ctx.fillStyle = isMaryValve ? 'rgba(255, 223, 115, 0.32)' : 'rgba(125, 211, 252, 0.22)';
  ctx.fillRect(bankX - 38, botY - 18 - fillH, 76, fillH);

  // Connecting Rod up toward main flywheel
  ctx.beginPath();
  ctx.moveTo(bankX, pistonY);
  ctx.lineTo(CX + (strokeIdx - 2) * 55, CY + 295);
  ctx.strokeStyle = activeStroke === strokeIdx ? '#f7d98c' : '#4a5c7a';
  ctx.lineWidth = 4;
  ctx.stroke();

  // Piston Head
  ctx.fillStyle = isMaryValve ? '#ffdf73' : (activeStroke === strokeIdx ? '#7dd3fc' : '#8a6d3b');
  ctx.fillRect(bankX - 36, pistonY - 10, 72, 16);

  // Labels
  ctx.fillStyle = '#f4e7c3';
  ctx.font = 'bold 11px Georgia';
  ctx.textAlign = 'center';
  ctx.fillText(title, bankX, topY - 10);
  const stepCount = activeStroke > strokeIdx ? 14 : (activeStroke < strokeIdx ? 0 : Math.ceil(localPhase * 14));
  ctx.fillStyle = isMaryValve ? '#ffdf73' : '#9eb0cf';
  ctx.font = '11px Georgia';
  ctx.fillText(isMaryValve ? '13 + MARY = 14' : `${stepCount} / 14 Steps`, bankX, botY + 18);
}

function render() {
  if (mode === 'drive') {
    progress += 0.0014;
    if (progress > 1.0) progress -= 1.0;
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
  document.getElementById('outCycle').innerText = `Stroke ${cyc} of 3 | Step ${stp} of 14`;
  document.getElementById('outNet').innerText = `${nodesLit} / 153 Nodes Woven`;
  document.getElementById('outRow').innerText = `Row ${activeRow} of 17 (T${activeRow} = ${tri(activeRow)})`;

  const mult3 = genIdx * 3;
  document.getElementById('outCube').innerText = genIdx === 42 ? "42 -> 72 -> 351 -> 153" : cubeChain(mult3);
  document.getElementById('outScript').innerText =
    genIdx === 41 ? "Matt 1:16: ex hes egennethe (Mary = 14th)" :
    genIdx === 42 ? "Matt 1:17 (3x14=42) -> John 21:11 (153)" :
    "Matt 1:2-16a: active egennesen ('begat')";

  ctx.clearRect(0, 0, W, H);

  const outerRot = -Math.PI / 2 - (progress * Math.PI * 2);
  const innerRot = -Math.PI / 2 + (progress * Math.PI * 2 * (42 / 17));
  const govRot = progress * Math.PI * 2 * 3;

  // Top Alignment Gate
  ctx.beginPath();
  ctx.moveTo(CX, 14); ctx.lineTo(CX - 14, 38); ctx.lineTo(CX + 14, 38); ctx.closePath();
  ctx.fillStyle = '#ffd97d'; ctx.fill();

  // 1. OUTER 42-TOOTH DRIVE GEAR
  drawGear(CX, CY, 396, 42, 9, outerRot, '#c9a45c', 'rgba(16, 28, 51, 0.78)');

  const cycleCols = ['#7dd3fc', '#c084fc', '#ffd97d'];
  for (let c = 0; c < 3; c++) {
    const aStart = outerRot + (c * 14 / 42) * Math.PI * 2;
    const aEnd = outerRot + ((c + 1) * 14 / 42) * Math.PI * 2 - 0.03;
    ctx.beginPath();
    ctx.arc(CX, CY, 372, aStart, aEnd);
    ctx.strokeStyle = cycleCols[c]; ctx.lineWidth = 5; ctx.stroke();
  }

  for (let g = 1; g <= 42; g++) {
    const a = outerRot + ((g - 1) / 42) * Math.PI * 2;
    const nx = CX + 345 * Math.cos(a);
    const ny = CY + 345 * Math.sin(a);

    ctx.beginPath();
    ctx.moveTo(CX + 312 * Math.cos(a), CY + 312 * Math.sin(a));
    ctx.lineTo(CX + 382 * Math.cos(a), CY + 382 * Math.sin(a));
    ctx.strokeStyle = g === genIdx ? '#ffd97d' : 'rgba(201, 164, 92, 0.22)';
    ctx.lineWidth = g === genIdx ? 3 : 1;
    ctx.stroke();

    ctx.beginPath();
    let rad = g === genIdx ? 11.5 : (g === 41 ? 9.5 : (g % 14 === 0 ? 8 : 5));
    let col = g === 41 ? '#ffdf73' : (g % 14 === 0 ? '#7dd3fc' : (g <= genIdx ? '#e6c27a' : '#2c3b57'));
    ctx.arc(nx, ny, rad, 0, Math.PI * 2);
    ctx.fillStyle = col; ctx.fill();

    if (g === genIdx || g === 14 || g === 28 || g === 41 || g === 42) {
      ctx.save();
      ctx.translate(CX + 322 * Math.cos(a), CY + 322 * Math.sin(a));
      ctx.rotate(a + Math.PI / 2);
      ctx.fillStyle = g === 41 ? '#ffdf73' : '#f4e7c3';
      ctx.font = 'bold 11px Georgia';
      ctx.textAlign = 'center';
      ctx.fillText(g === 41 ? 'MARY' : String(g), 0, 0);
      ctx.restore();
    }
  }

  // 2. COUNTER-ROTATING 17-TOOTH TRANSMISSION GEAR
  drawGear(CX, CY, 292, 17, 8, innerRot, '#7dd3fc', 'rgba(10, 19, 36, 0.88)');

  for (let r = 1; r <= 17; r++) {
    const a = innerRot + ((r - 1) / 17) * Math.PI * 2;
    const rx = CX + 265 * Math.cos(a);
    const ry = CY + 265 * Math.sin(a);
    ctx.beginPath();
    ctx.arc(rx, ry, r === activeRow ? 9.5 : 5.5, 0, Math.PI * 2);
    ctx.fillStyle = r <= activeRow ? '#7dd3fc' : '#24324d';
    ctx.fill();

    ctx.fillStyle = r <= activeRow ? '#ffffff' : '#6e82a6';
    ctx.font = 'bold 10px Georgia';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(String(r), rx, ry);
  }

  // 3. VESICA PISCIS HOUSING
  const vpShift = 64 + Math.sin(progress * Math.PI * 2) * 10;
  [-vpShift, vpShift].forEach(dx => {
    ctx.beginPath();
    ctx.arc(CX + dx, CY, 142, 0, Math.PI * 2);
    ctx.strokeStyle = 'rgba(255, 217, 125, 0.40)';
    ctx.lineWidth = 2;
    ctx.stroke();
  });

  // 4. CENTRAL 153-NODE TRIANGULAR NET
  const apexY = CY - 185, baseY = CY + 155, triH = baseY - apexY;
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
      ctx.strokeStyle = rowStart <= nodesLit ? 'rgba(255, 217, 125, 0.45)' : 'rgba(110, 130, 166, 0.14)';
      ctx.lineWidth = rowStart <= nodesLit ? 1.4 : 0.8;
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
      ctx.beginPath();
      const isHead = cnt === nodesLit;
      ctx.arc(x, y, isHead ? 7.5 : (cnt < nodesLit ? 4.3 : 2.7), 0, Math.PI * 2);
      ctx.fillStyle = isHead ? '#7dd3fc' : (cnt < nodesLit ? '#fff2b2' : '#24324d');
      ctx.fill();
      cnt++;
    }
  }

  ctx.fillStyle = '#ffd97d';
  ctx.font = 'bold 14px Georgia';
  ctx.textAlign = 'center';
  ctx.fillText(`NET: ${nodesLit} / 153   |   GEN: ${genIdx} / 42`, CX, CY + 192);

  // 5. LOWER DRIVETRAIN: THREE 14-GENERATION STROKE PISTONS + CUBIC GOVERNOR GEAR
  drawPistonBank(150, 'STROKE I: ABRAHAM->DAVID', 1, cyc, localPhase, false);
  drawPistonBank(320, 'STROKE II: DAVID->EXILE', 2, cyc, localPhase, false);
  drawPistonBank(490, 'STROKE III: EXILE->CHRIST', 3, cyc, localPhase, genIdx >= 41);

  // Coupled Cubic Governor Wheel on bottom right (meshed to main ring)
  const gx = 735, gy = 935;
  ctx.beginPath();
  ctx.moveTo(CX + 260, CY + 295);
  ctx.lineTo(gx, gy);
  ctx.strokeStyle = '#8a6d3b'; ctx.lineWidth = 4; ctx.stroke();

  drawGear(gx, gy, 74, 15, 7, govRot, '#ffd97d', '#0c1526');
  ctx.fillStyle = '#b8a378';
  ctx.font = 'bold 11px Georgia';
  ctx.textAlign = 'center';
  ctx.fillText('CUBIC GOVERNOR', gx, gy - 92);
  ctx.fillStyle = '#ffd97d';
  ctx.font = 'bold 15px Georgia';
  ctx.fillText('42 -> 153', gx, gy - 4);
  ctx.fillStyle = '#7dd3fc';
  ctx.font = '11px Georgia';
  ctx.fillText('1^3+5^3+3^3', gx, gy + 15);

  requestAnimationFrame(render);
}
requestAnimationFrame(render);
</script>
</body>
</html>
"""

components.html(HTML_ENGINE, height=960, scrolling=False)
