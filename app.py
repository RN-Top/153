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
    margin: 0; padding: 8px 6px 18px 6px; background: #050811; color: #f3e6c8;
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    display: flex; flex-direction: column; align-items: center;
  }
  .header { text-align: center; margin-bottom: 8px; }
  .title {
    font-family: Georgia, "Times New Roman", serif; font-size: 19px; font-weight: 700;
    letter-spacing: 1.8px; color: #edd08c; text-transform: uppercase;
  }
  .subtitle {
    font-size: 10.5px; letter-spacing: 1.3px; color: #8c9bb8;
    text-transform: uppercase; margin-top: 2px;
  }
  .toolbar {
    display: flex; flex-wrap: wrap; gap: 6px; justify-content: center;
    width: 100%; max-width: 780px; margin-bottom: 8px;
  }
  button {
    background: linear-gradient(180deg, #13203b 0%, #0b1324 100%);
    color: #ebd094; border: 1px solid #6e562d; border-radius: 6px;
    padding: 7px 11px; font-size: 11px; font-weight: 600; letter-spacing: 0.4px;
    cursor: pointer; touch-action: manipulation; transition: all 0.15s ease;
    box-shadow: 0 2px 6px rgba(0,0,0,0.45);
  }
  button:hover { border-color: #d4af61; color: #fff4d4; }
  button.active {
    background: linear-gradient(180deg, #e0be72 0%, #a8833c 100%);
    color: #070c17; border-color: #f7df9e;
  }
  .telemetry {
    display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr));
    gap: 8px; width: 100%; max-width: 780px; margin-bottom: 8px;
  }
  .panel {
    background: linear-gradient(180deg, rgba(16,27,48,0.92) 0%, rgba(9,16,30,0.96) 100%);
    border: 1px solid rgba(196, 158, 86, 0.38); border-radius: 8px;
    padding: 8px 10px; text-align: center;
    box-shadow: inset 0 1px 0 rgba(255,235,180,0.08), 0 4px 12px rgba(0,0,0,0.4);
  }
  .pk { font-size: 9.5px; color: #9aa8c4; text-transform: uppercase; letter-spacing: 1.1px; }
  .pv {
    font-family: Georgia, serif; font-size: 14px; color: #fae09e;
    font-weight: 700; margin-top: 2px;
  }
  .ps { font-size: 10.5px; color: #7dd3fc; margin-top: 2px; }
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
  .story-box {
    width: 100%; max-width: 740px; margin-top: 10px;
    background: linear-gradient(180deg, rgba(14,24,44,0.95) 0%, rgba(8,14,26,0.98) 100%);
    border: 1px solid rgba(212, 175, 97, 0.45); border-radius: 10px;
    padding: 12px 15px; box-shadow: 0 8px 24px rgba(0,0,0,0.5);
  }
  .story-head {
    display: flex; justify-content: space-between; align-items: center;
    border-bottom: 1px solid rgba(212, 175, 97, 0.22); padding-bottom: 6px; margin-bottom: 7px;
  }
  .story-phase {
    font-family: Georgia, serif; font-size: 14px; font-weight: bold; color: #ffdf73;
  }
  .story-ref {
    font-size: 11px; font-weight: 600; color: #7dd3fc; letter-spacing: 0.6px;
  }
  .story-body {
    font-size: 13px; line-height: 1.5; color: #e8dcc4;
  }
</style>
</head>
<body>
  <div class="header">
    <div class="title">153 // Covenant &amp; Pattern Engine</div>
    <div class="subtitle">Crank or Tap Any Tooth &bull; Old Covenant (1-40) &rarr; Mary Bridge (41) &rarr; Unbroken Net (153)</div>
  </div>

  <div class="toolbar">
    <button id="bDrag" class="active" onclick="setMode('drag')">Manual Crank</button>
    <button id="bDrive" onclick="setMode('drive')">Run Engine</button>
    <button onclick="smoothJump(14)">14: David</button>
    <button onclick="smoothJump(28)">28: Exile</button>
    <button onclick="smoothJump(40)">40: Joseph (Stall)</button>
    <button onclick="smoothJump(41)">41: Mary Bridge</button>
    <button onclick="smoothJump(42)">42 &rarr; 153 Net</button>
  </div>

  <div class="telemetry">
    <div class="panel">
      <div class="pk">Covenant Line (Matt 1:17)</div>
      <div class="pv" id="outGen">41. MARY (14th Bridge)</div>
      <div class="ps" id="outCycle">Stroke 3 of 3 &bull; Step 14 of 14</div>
    
