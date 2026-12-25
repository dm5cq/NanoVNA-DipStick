#!/usr/bin/env python3
# Writes messungen.html (German first) and measurements.html (English first) from one source.
# DM5CQ fork of DipStick for the original NanoVNA-F. GPL v3 or later.
import os, json
HERE = os.path.dirname(os.path.abspath(__file__))

T = {
 "de": {
  "title": "NanoVNA-F Messungen – DipStick DM5CQ", "h1": "NanoVNA-F · Messungen am PC",
  "connect": "Mit NanoVNA verbinden", "disconnect": "Trennen", "read": "Gespeicherte Messungen lesen",
  "file": "Text-Datei laden", "allpng": "Alle als PNG", "compare": "Ausgewählte vergleichen",
  "report": "Bericht drucken / als PDF", "shot": "Bildschirmfoto vom Gerät", "live": "Live-Ansicht",
  "livestart": "Live starten", "livestop": "Live anhalten", "from": "von MHz", "to": "bis MHz", "points": "Punkte",
  "status0": "Noch nicht verbunden.", "noserial": "Dieser Browser kann kein USB-Seriell. Bitte Chrome oder Edge nehmen.",
  "noport": "Kein Port gewählt.", "connected": "Verbunden.", "reading": "Lese den Speicher …",
  "noanswer": "Keine Antwort vom Gerät", "error": "Fehler: ", "nodata": "In der Antwort waren keine Daten. Ist die DM5CQ-Firmware drauf?",
  "found": "%n Messung(en) gefunden.", "none": "Keine Messungen im Gerät. Am Gerät in Antenna Check mit SAVE speichern.",
  "measurement": "Messung", "best": "bestes SWR bei", "w2": "2:1-Breite", "edge": " (bis Rand)",
  "words": ["GUT", "OK", "HOCH", "SCHLECHT"], "foot": "NanoVNA-F · DipStick DM5CQ · grün bis 1,5 · blau bis 2,5 · orange unter 3 · rot ab 3",
  "to2": "bis", "pts": "Punkte", "saved": "in SAVED Nr.", "old": "alter Speicher (bis V6)",
  "png": "Bild (PNG)", "csv": "Tabelle (CSV)", "s1p": "Touchstone (.s1p)", "select": "auswählen",
  "pick2": "Bitte mindestens zwei Messungen auswählen (Haken).", "pick1": "Bitte mindestens eine Messung auswählen (Haken).",
  "cmptitle": "Vergleich", "pct": "verschiedene Bänder: Position im eigenen Bereich (0–100 %)", "shotbusy": "Hole das Bildschirmfoto …", "shotok": "Bildschirmfoto geholt.",
  "liveon": "Live: misst …", "liveoff": "Live angehalten.", "needconn": "Erst mit dem NanoVNA verbinden.",
  "rangebad": "Bitte einen Bereich von 0,05 bis 1300 MHz eingeben (von kleiner als bis).",
  "reptitle": "Messbericht", "repdate": "Datum", "repcall": "Rufzeichen", "reptable": ["Nr.", "Name / Band", "Bestes SWR", "bei MHz", "2:1-Breite"],
  "help": "<b>So geht es:</b> NanoVNA-F mit USB an den PC, einschalten. <b>„Mit NanoVNA verbinden“</b> klicken und den COM-Port wählen "
          "(nur Chrome oder Edge). Dann <b>„Gespeicherte Messungen lesen“</b>. Messungen speichert man am Gerät in <b>Antenna Check</b> mit "
          "<b>SAVE</b>; es werden die letzten 50 aufgehoben. Haken setzen, dann <b>vergleichen</b> oder <b>Bericht drucken</b> "
          "(im Druckfenster „Als PDF speichern“ wählen). <b>Live-Ansicht</b>: Bereich eingeben, das Gerät misst laufend und die Kurve läuft hier mit.",
  "other": "English", "otherfile": "measurements.html", "lang": "de",
 },
 "en": {
  "title": "NanoVNA-F measurements – DipStick DM5CQ", "h1": "NanoVNA-F · measurements on the PC",
  "connect": "Connect to the NanoVNA", "disconnect": "Disconnect", "read": "Read saved measurements",
  "file": "Load a text file", "allpng": "All as PNG", "compare": "Compare selected",
  "report": "Print report / save as PDF", "shot": "Screenshot of the unit", "live": "Live view",
  "livestart": "Start live", "livestop": "Stop live", "from": "from MHz", "to": "to MHz", "points": "points",
  "status0": "Not connected yet.", "noserial": "This browser has no USB serial. Please use Chrome or Edge.",
  "noport": "No port chosen.", "connected": "Connected.", "reading": "Reading the memory …",
  "noanswer": "No answer from the unit", "error": "Error: ", "nodata": "No data in the answer. Is the DM5CQ firmware installed?",
  "found": "%n measurement(s) found.", "none": "No measurements in the unit. Save one with SAVE in Antenna Check.",
  "measurement": "Measurement", "best": "best SWR at", "w2": "2:1 width", "edge": " (to the edge)",
  "words": ["GOOD", "OK", "HIGH", "BAD"], "foot": "NanoVNA-F · DipStick DM5CQ · green to 1.5 · blue to 2.5 · orange under 3 · red from 3",
  "to2": "to", "pts": "points", "saved": "in SAVED no.", "old": "old memory (up to V6)",
  "png": "Picture (PNG)", "csv": "Table (CSV)", "s1p": "Touchstone (.s1p)", "select": "select",
  "pick2": "Please tick at least two measurements.", "pick1": "Please tick at least one measurement.",
  "cmptitle": "Comparison", "pct": "different bands: position in each one's own range (0–100 %)", "shotbusy": "Fetching the screenshot …", "shotok": "Screenshot fetched.",
  "liveon": "Live: measuring …", "liveoff": "Live stopped.", "needconn": "Connect to the NanoVNA first.",
  "rangebad": "Please enter a range from 0.05 to 1300 MHz (from lower than to).",
  "reptitle": "Measurement report", "repdate": "Date", "repcall": "Call sign", "reptable": ["No.", "Name / band", "Best SWR", "at MHz", "2:1 width"],
  "help": "<b>How:</b> NanoVNA-F on USB, switched on. Click <b>“Connect to the NanoVNA”</b> and pick the serial port (Chrome or Edge only). "
          "Then <b>“Read saved measurements”</b>. Measurements are saved on the unit in <b>Antenna Check</b> with <b>SAVE</b>; the newest 50 are kept. "
          "Tick some, then <b>compare</b> them or <b>print a report</b> (choose “Save as PDF” in the print dialog). "
          "<b>Live view</b>: enter a range; the unit measures over and over and the curve follows here.",
  "other": "Deutsch", "otherfile": "messungen.html", "lang": "en",
 },
}

PAGE = r'''<!DOCTYPE html>
<html lang="@lang@">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>@title@</title>
<!--
  DipStick DM5CQ (original NanoVNA-F): reads the measurements saved with SAVE over USB (Web Serial, Chrome or Edge),
  makes pictures, CSV and Touchstone files, compares measurements, prints a report, shows a live sweep and fetches a
  screenshot of the unit. Without a unit: load a saved "dump" output as a text file.
  Memory: 50 records of 1 KB from 0x0805C800 (from V0.2-DM5CQ-7), 20 from 0x08047800 before (NANOVNA_F/dm5cq_f1.c).
  Written by tools/dm5cq/make_pages.py. GPL v3 or later.
-->
<style>
  :root { --bg:#000; --panel:#1a1a1a; --text:#f0f0f0; --muted:#bebebe; --accent:#ffd000; --border:#444;
          --green:#2ee07f; --blue:#4da3ff; --orange:#ff9e1b; --red:#ff4040; }
  * { box-sizing: border-box; }
  body { margin:0; background:var(--bg); color:var(--text); font: 20px/1.45 "Atkinson Hyperlegible", system-ui, sans-serif; }
  header { padding:20px 24px; border-bottom:3px solid var(--accent); display:flex; justify-content:space-between; align-items:center; }
  h1 { margin:0; font-size:30px; color:var(--accent); }
  header a { color:var(--accent); font-weight:700; }
  main { padding:20px 24px; max-width:1300px; }
  .bar { display:flex; flex-wrap:wrap; gap:14px; align-items:center; margin-bottom:14px; }
  button, label.btn { font:inherit; font-weight:700; background:var(--accent); color:#000; border:0; border-radius:6px;
          padding:12px 22px; cursor:pointer; }
  button.sec, label.btn.sec { background:var(--panel); color:var(--accent); border:2px solid var(--accent); }
  button:disabled { opacity:.4; cursor:default; }
  input[type=number], select { font:inherit; font-weight:700; width:8em; padding:8px; background:var(--panel); color:var(--text); border:2px solid var(--border); border-radius:6px; }
  #status { color:var(--muted); font-weight:700; }
  .err { color:var(--red) !important; }
  .card { background:var(--panel); border-left:6px solid var(--accent); border-radius:6px; margin:0 0 22px; padding:16px 18px; }
  .card h2 { margin:0 0 8px; font-size:24px; display:flex; gap:14px; align-items:center; }
  .card h2 input { width:28px; height:28px; }
  .meta { color:var(--muted); margin-bottom:10px; }
  .row { display:flex; gap:12px; flex-wrap:wrap; margin-top:10px; }
  canvas { width:100%; max-width:1000px; height:auto; border:1px solid var(--border); display:block; background:#000; }
  .help { color:var(--muted); max-width:1000px; }
  .help b { color:var(--text); }
  .tool { border-left-color:#00e5ff; }
  .hidden { display:none; }
</style>
</head>
<body>
<header><h1>@h1@ <small style="font-size:16px;color:var(--muted)">· PAGE_VERSION</small></h1><a href="@otherfile@">@other@</a></header>
<main>
  <div class="bar">
    <button id="connect">@connect@</button>
    <button id="read" disabled>@read@</button>
    <label class="btn sec">@file@<input id="file" type="file" accept=".txt,.log" hidden></label>
    <span id="status">@status0@</span>
  </div>
  <div class="bar">
    <button id="allpng" class="sec" disabled>@allpng@</button>
    <button id="compare" class="sec" disabled>@compare@</button>
    <button id="report" class="sec" disabled>@report@</button>
    <button id="shot" class="sec" disabled>@shot@</button>
  </div>
  <div class="bar">
    <b>@live@:</b>
    <label>@from@ <input id="lf0" type="number" step="0.001" value="14.000"></label>
    <label>@to@ <input id="lf1" type="number" step="0.001" value="14.350"></label>
    <label>@points@ <select id="lpts"><option>51</option><option selected>101</option><option>201</option></select></label>
    <button id="live" class="sec" disabled>@livestart@</button>
  </div>
  <p class="help">@help@</p>
  <div id="tools"></div>
  <div id="list"></div>
</main>
<script>
"use strict";
const L = @json@;
const AREAS = [{ addr: 0x0805C800, n: 50, old: false }, { addr: 0x08047800, n: 20, old: true }];
const LOG_SIZE = 0x400, MAGIC = 0x51434D44, PTS_MAX = 201, NAME_OFF = 852, NAME_LEN = 14;
const $ = id => document.getElementById(id);
let records = [];
const sleep = ms => new Promise(r => setTimeout(r, ms));
function status(t, bad) { const s = $("status"); s.textContent = t; s.classList.toggle("err", !!bad); }

// ---- the unit on Web Serial: one port kept open, everything it sends collected in dev.text ----
const dev = { port: null, writer: null, reader: null, text: "", busy: false };
async function devOpen() {
  if (!("serial" in navigator)) { status(L.noserial, true); return false; }
  try { dev.port = await navigator.serial.requestPort(); } catch (e) { status(L.noport); return false; }
  await dev.port.open({ baudRate: 115200 });
  dev.writer = dev.port.writable.getWriter(); dev.reader = dev.port.readable.getReader();
  const dec = new TextDecoder();
  (async () => { try { for (;;) { const { value, done } = await dev.reader.read(); if (done) break; if (value) dev.text += dec.decode(value, { stream: true }); } } catch (_) {} })();
  await devCmd("", t => t.includes("ch> "), 3000);
  return true;
}
async function devClose() {
  try { await dev.reader.cancel(); } catch (_) {}
  try { dev.reader.releaseLock(); dev.writer.releaseLock(); await dev.port.close(); } catch (_) {}
  dev.port = null;
}
// send a line, wait until pred(answer) or ms pass
async function devCmd(line, pred, ms) {
  while (dev.busy) await sleep(20);
  dev.busy = true;
  try {
    dev.text = "";
    await dev.writer.write(new TextEncoder().encode(line + "\r"));
    const end = Date.now() + ms;
    while (!pred(dev.text)) { if (Date.now() > end) throw new Error(L.noanswer); await sleep(25); }
    return dev.text;
  } finally { dev.busy = false; }
}
const prompted = t => /\r?\nch> $/.test(t);

async function connect() {
  if (dev.port) { liveStop(); await devClose(); setConnected(false); status(L.status0); return; }
  try { if (await devOpen()) { setConnected(true); status(L.connected); await readSaved(); } }
  catch (e) { status(L.error + e.message, true); try { await devClose(); } catch (_) {} setConnected(false); }
}
function setConnected(on) {
  $("connect").textContent = on ? L.disconnect : L.connect;
  for (const id of ["read", "shot", "live"]) $(id).disabled = !on;
}
async function readSaved() {
  try {
    status(L.reading);
    let text = "";
    for (const a of AREAS) text += await devCmd(`dump 0x${a.addr.toString(16)} ${a.n * LOG_SIZE}`, t => /sum \d+\s*\r?\n/.test(t) || /range:|\?\r/.test(t), 30000);
    parseDump(text);
  } catch (e) { status(L.error + e.message, true); }
}

// ---- dump text: hex lines "0805C800:0A1B..." ----
function parseDump(text) {
  const mem = new Map();
  let got = 0;
  for (const line of text.split(/\r?\n/)) {
    const m = /^([0-9A-Fa-f]{8}):([0-9A-Fa-f]+)\s*$/.exec(line.trim());
    if (!m) continue;
    const base = parseInt(m[1], 16);
    for (let i = 0; i + 1 < m[2].length; i += 2) { mem.set(base + i / 2, parseInt(m[2].substr(i, 2), 16)); got++; }
  }
  if (!got) { status(L.nodata, true); return; }
  records = [];
  for (const a of AREAS) {
    const bytes = new Uint8Array(a.n * LOG_SIZE).fill(0xFF);
    for (let k = 0; k < bytes.length; k++) { const v = mem.get(a.addr + k); if (v !== undefined) bytes[k] = v; }
    const dv = new DataView(bytes.buffer);
    for (let s = 0; s < a.n; s++) {
      const o = s * LOG_SIZE;
      if (dv.getUint32(o, true) !== MAGIC) continue;
      const n = dv.getUint16(o + 6, true);
      if (n < 2 || n > PTS_MAX) continue;
      const str = (at, len) => { let t = ""; for (let i = 0; i < len; i++) { const c = bytes[o + at + i]; if (!c || c === 0xFF) break; t += String.fromCharCode(c); } return t; };
      const r = { seq: dv.getUint16(o + 4, true), n, f0: dv.getUint32(o + 8, true), f1: dv.getUint32(o + 12, true),
                  swr: dv.getUint16(o + 16, true) / 100, saved: dv.getUint16(o + 18, true), fdip: dv.getUint32(o + 20, true),
                  call: str(24, 12), band: str(36, 8), name: a.old ? "" : str(NAME_OFF, NAME_LEN), old: a.old, g: [] };
      for (let i = 0; i < n; i++) r.g.push([dv.getInt16(o + 48 + i * 4, true) / 16383, dv.getInt16(o + 50 + i * 4, true) / 16383]);
      records.push(r);
    }
  }
  records.sort((x, y) => (x.old - y.old) || (y.seq - x.seq));
  status(records.length ? L.found.replace("%n", records.length) : L.none);
  render();
}

// ---- the numbers ----
const freq = (r, i) => r.f0 + (r.f1 - r.f0) * i / (r.n - 1);
function point(r, i) {
  const [gr, gi] = r.g[i], m = Math.hypot(gr, gi);
  const swr = m >= 0.999 ? 99.9 : (1 + m) / (1 - m);
  const d = (1 - gr) ** 2 + gi ** 2, R = 50 * (1 - gr * gr - gi * gi) / d, X = 50 * 2 * gi / d;
  return { f: freq(r, i), swr, R, X, rl: m > 0 ? -20 * Math.log10(m) : 99 };
}
const swrColor = s => s < 1.505 ? "#2ee07f" : s < 2.505 ? "#4da3ff" : s < 2.995 ? "#ff9e1b" : "#ff4040";
const swrWord = s => L.words[s < 1.505 ? 0 : s < 2.505 ? 1 : s < 2.995 ? 2 : 3];
const mhz = (f, d = 3) => (f / 1e6).toFixed(d);
const title = r => r.name || r.band || "?";
const name = r => `SWR_${(r.call || "NanoVNA").replace(/[^A-Za-z0-9-]/g, "_")}_${(r.name || r.band || "band").replace(/[^A-Za-z0-9-]/g, "_")}_Nr${r.seq}${r.old ? "_alt" : ""}`;
// where the curve crosses 2:1, and the 2:1 width around the best point (null if the best is not under 2)
function cross2(r) {
  const cr = [];
  for (let i = 0; i < r.n - 1; i++) {
    const a = point(r, i).swr, b = point(r, i + 1).swr;
    if ((a - 2) * (b - 2) <= 0 && a !== b) cr.push(freq(r, i) + (freq(r, i + 1) - freq(r, i)) * (2 - a) / (b - a));
  }
  let w = null;
  if (r.swr < 2) {
    const lo = cr.filter(f => f <= r.fdip).pop(), hi = cr.find(f => f >= r.fdip);
    w = { w: (hi ?? r.f1) - (lo ?? r.f0), edge: lo === undefined || hi === undefined };
  }
  return { cr, w };
}

// ---- the grid both pictures share: SWR zones, lines every 0.1, frequency lines at round steps ----
function grid(c, X0, Y0, GW, GH, f0, f1, top, sy, unit = "MHz") {
  const fx = f => X0 + (f - f0) / ((f1 - f0) || 1) * GW;
  for (const [a, b, col] of [[1, 1.5, "rgba(46,224,127,.10)"], [1.5, 2.5, "rgba(77,163,255,.10)"], [2.5, 3, "rgba(255,158,27,.12)"], [3, top, "rgba(255,64,64,.10)"]])
    if (b > a && a < top) { c.fillStyle = col; c.fillRect(X0, sy(Math.min(b, top)), GW, sy(a) - sy(Math.min(b, top))); }
  const fine = top <= 3 ? 0.1 : top <= 5 ? 0.25 : 0.5, major = top <= 3 ? 0.5 : 1;
  c.textAlign = "right";
  for (let k = 0; ; k++) {
    const g = +(1 + k * fine).toFixed(2); if (g > top + 1e-6) break;
    const isMaj = Math.abs(g / major - Math.round(g / major)) < 1e-6;
    c.setLineDash(g === 2 ? [10, 8] : []);
    c.strokeStyle = g === 2 ? "#3fa06f" : isMaj ? "#555" : "#2a2a2a"; c.lineWidth = g === 2 ? 3 : isMaj ? 1.5 : 1;
    c.beginPath(); c.moveTo(X0, sy(g)); c.lineTo(X0 + GW, sy(g)); c.stroke();
    if (isMaj || g === 2) { c.fillStyle = g === 2 ? "#5fd39a" : "#d0d0d0"; c.font = "bold 24px sans-serif"; c.fillText(g === 2 ? "2:1" : g.toFixed(1), X0 - 10, sy(g) + 8); }
    else if (top <= 3) { c.fillStyle = "#777"; c.font = "15px sans-serif"; c.fillText(g.toFixed(1), X0 - 10, sy(g) + 5); }
  }
  c.setLineDash([]);
  const span = (f1 - f0) || 1, raw = span / 10, p10 = 10 ** Math.floor(Math.log10(raw));
  let st = p10; for (const k of [1, 2, 2.5, 5, 10]) if (k * p10 >= raw) { st = k * p10; break; }
  const dec = st >= 1e6 ? 0 : st >= 1e5 ? 1 : st >= 1e4 ? 2 : 3;
  const first = Math.ceil(f0 / st) * st;
  c.textAlign = "center"; c.font = "bold 20px sans-serif";
  for (let k = 0, f = first; f <= f1 + 1; k++, f = first + k * st) {
    const x = fx(f), lab = k % 2 === 0;
    c.strokeStyle = lab ? "#444" : "#2a2a2a"; c.lineWidth = 1; c.beginPath(); c.moveTo(x, Y0); c.lineTo(x, Y0 + GH); c.stroke();
    c.strokeStyle = "#888"; c.beginPath(); c.moveTo(x, Y0 + GH); c.lineTo(x, Y0 + GH + 8); c.stroke();
    if (lab && x - X0 > 70 && X0 + GW - x > 70) { c.fillStyle = "#d0d0d0"; c.fillText(mhz(f, dec), x, Y0 + GH + 30); }
  }
  c.strokeStyle = "#666"; c.lineWidth = 2; c.strokeRect(X0, Y0, GW, GH);
  c.fillStyle = "#f0f0f0"; c.font = "bold 22px sans-serif";
  c.textAlign = "left"; c.fillText(mhz(f0), X0, Y0 + GH + 58);
  c.textAlign = "center"; c.fillText(unit, X0 + GW / 2, Y0 + GH + 58);
  c.textAlign = "right"; c.fillText(mhz(f1), X0 + GW, Y0 + GH + 58);
  return fx;
}
function topOf(recs) {
  let top = 3; for (const r of recs) for (let i = 0; i < r.n; i++) top = Math.max(top, Math.min(point(r, i).swr, 10));
  return top <= 3 ? 3 : top <= 5 ? 5 : 10;
}

// ---- one measurement, in the DipStick look ----
function draw(r, cv) {
  const W = 1200, H = 760; cv.width = W; cv.height = H;
  const c = cv.getContext("2d");
  c.fillStyle = "#000"; c.fillRect(0, 0, W, H);
  c.fillStyle = "#ffd000"; c.fillRect(0, 0, W, 64);
  c.fillStyle = "#000"; c.font = "bold 34px sans-serif"; c.textBaseline = "middle"; c.textAlign = "left";
  const head = [r.call || "NanoVNA-F", r.name ? `${r.name} (${r.band})` : r.band, r.live ? "LIVE" : `${L.measurement} ${r.seq}`].filter(Boolean);
  c.fillText(head.join("  ·  "), 24, 33);
  const best = r.swr;
  c.fillStyle = swrColor(best); c.font = "bold 96px sans-serif"; c.textBaseline = "alphabetic";
  c.fillText(best < 9.99 ? best.toFixed(2) : "HI", 24, 180);
  c.font = "bold 34px sans-serif"; c.fillText(swrWord(best), 300, 130);
  c.fillStyle = "#f0f0f0"; c.font = "bold 28px sans-serif";
  c.fillText(`${L.best} ${mhz(r.fdip)} MHz`, 300, 172);
  const X0 = 90, Y0 = 220, GW = W - 130, GH = 440, top = topOf([r]);
  const sy = s => Y0 + GH - (Math.min(s, top) - 1) / (top - 1) * GH, sx = i => X0 + i * GW / (r.n - 1);
  const fx = grid(c, X0, Y0, GW, GH, r.f0, r.f1, top, sy);
  c.lineWidth = 6; c.lineCap = "round"; c.lineJoin = "round";
  for (let i = 0; i < r.n - 1; i++) {
    const a = point(r, i), b = point(r, i + 1);
    c.strokeStyle = swrColor(a.swr); c.beginPath(); c.moveTo(sx(i), sy(a.swr)); c.lineTo(sx(i + 1), sy(b.swr)); c.stroke();
  }
  const id = Math.round((r.fdip - r.f0) / ((r.f1 - r.f0) || 1) * (r.n - 1));
  if (id >= 0 && id < r.n) {
    const xd = sx(id); c.strokeStyle = "#ff40ff"; c.lineWidth = 2; c.beginPath(); c.moveTo(xd, Y0); c.lineTo(xd, Y0 + GH); c.stroke();
    c.fillStyle = "#ff40ff"; c.beginPath(); c.moveTo(xd - 9, Y0); c.lineTo(xd + 9, Y0); c.lineTo(xd, Y0 + 12); c.fill();
    c.fillStyle = "#fff"; c.font = "bold 20px sans-serif"; c.textAlign = xd > X0 + GW - 200 ? "right" : "left";
    c.fillText(`${best.toFixed(2)} @ ${mhz(r.fdip)}`, xd + (c.textAlign === "left" ? 8 : -8), Math.min(sy(best) + 30, Y0 + GH - 8));
  }
  const { cr, w } = cross2(r);
  c.fillStyle = "#5fd39a"; c.font = "bold 18px sans-serif";
  for (const f of cr.slice(0, 4)) { const x = fx(f); c.beginPath(); c.arc(x, sy(2), 6, 0, 7); c.fill();
    c.textAlign = x > X0 + GW - 80 ? "right" : x < X0 + 80 ? "left" : "center"; c.fillText(mhz(f, 2), x, sy(2) - 14); }
  if (w) { c.textAlign = "right"; c.font = "bold 26px sans-serif"; c.fillText(`${L.w2} ${(w.w / 1e6).toFixed(3)} MHz${w.edge ? L.edge : ""}`, W - 24, 172); }
  c.textAlign = "left"; c.fillStyle = "#bebebe"; c.font = "18px sans-serif"; c.fillText(L.foot, X0, H - 14);
}

// ---- several measurements in one picture ----
const CMP_COL = ["#4da3ff", "#ff9e1b", "#2ee07f", "#ff40ff", "#00e5ff", "#ffd000", "#ff4040", "#c0c0c0"];
function drawCompare(recs, cv) {
  const W = 1200, rowsH = 34 * recs.length, H = 640 + rowsH; cv.width = W; cv.height = H;
  const c = cv.getContext("2d");
  c.fillStyle = "#000"; c.fillRect(0, 0, W, H);
  c.fillStyle = "#ffd000"; c.fillRect(0, 0, W, 64);
  c.fillStyle = "#000"; c.font = "bold 34px sans-serif"; c.textBaseline = "middle"; c.textAlign = "left";
  c.fillText(`${recs[0].call || "NanoVNA-F"}  ·  ${L.cmptitle}`, 24, 33);
  c.textBaseline = "alphabetic";
  // one frequency axis if the ranges overlap; otherwise each across its own range, in percent of it
  const same = Math.max(...recs.map(r => r.f0)) < Math.min(...recs.map(r => r.f1));
  const f0 = same ? Math.min(...recs.map(r => r.f0)) : 0, f1 = same ? Math.max(...recs.map(r => r.f1)) : 100e6;
  const X0 = 90, Y0 = 100, GW = W - 130, GH = 420, top = topOf(recs);
  const sy = s => Y0 + GH - (Math.min(s, top) - 1) / (top - 1) * GH;
  const fx = grid(c, X0, Y0, GW, GH, f0, f1, top, sy, same ? "MHz" : L.pct);
  recs.forEach((r, k) => {
    c.strokeStyle = CMP_COL[k % CMP_COL.length]; c.lineWidth = 5; c.lineCap = "round"; c.lineJoin = "round";
    c.beginPath();
    for (let i = 0; i < r.n; i++) { const x = fx(same ? freq(r, i) : 100e6 * i / (r.n - 1)), y = sy(point(r, i).swr); i ? c.lineTo(x, y) : c.moveTo(x, y); }
    c.stroke();
    const y = Y0 + GH + 100 + k * 34;
    c.fillStyle = CMP_COL[k % CMP_COL.length]; c.fillRect(X0, y - 20, 40, 10);
    c.fillStyle = "#f0f0f0"; c.font = "bold 22px sans-serif"; c.textAlign = "left";
    c.fillText(`${L.measurement} ${r.seq}${r.old ? "*" : ""} · ${title(r)} · ${r.swr.toFixed(2)} @ ${mhz(r.fdip)} MHz`, X0 + 56, y - 8);
  });
}

// ---- report: a page with the pictures and a table, for the printer or "Save as PDF" ----
function report(recs) {
  const win = window.open("", "_blank");
  if (!win) return;
  const rows = recs.map(r => { const { w } = cross2(r);
    return `<tr><td>${r.seq}${r.old ? "*" : ""}</td><td>${title(r)}${r.name ? " (" + r.band + ")" : ""}</td><td>${r.swr.toFixed(2)}</td><td>${mhz(r.fdip)}</td><td>${w ? (w.w / 1e6).toFixed(3) + " MHz" + (w.edge ? L.edge : "") : "-"}</td></tr>`; }).join("");
  const pics = recs.map(r => { const cv = document.createElement("canvas"); draw(r, cv); return `<img src="${cv.toDataURL()}">`; }).join("");
  const call = recs.find(r => r.call)?.call || "";
  win.document.write(`<!DOCTYPE html><html lang="${L.lang}"><head><meta charset="utf-8"><title>${L.reptitle} ${call}</title>
    <style>body{font:14pt/1.4 "Atkinson Hyperlegible",system-ui,sans-serif;margin:16mm}h1{margin:0 0 4mm}table{border-collapse:collapse;margin:4mm 0 8mm}
    td,th{border:1px solid #888;padding:2mm 4mm;text-align:left}img{width:100%;margin:0 0 6mm;page-break-inside:avoid}</style></head><body>
    <h1>${L.reptitle}</h1><p>${L.repcall}: <b>${call || "-"}</b> &nbsp; ${L.repdate}: <b>${new Date().toLocaleDateString(L.lang)}</b> &nbsp; NanoVNA-F · DipStick DM5CQ</p>
    <table><tr>${L.reptable.map(h => `<th>${h}</th>`).join("")}</tr>${rows}</table>${pics}
    <script>window.onload=()=>setTimeout(()=>window.print(),300)<\/script></body></html>`);
  win.document.close();
}

// ---- screenshot: "capture" gives "capture W H", runs of 6 hex digits (RGB565, count-1), then "end" ----
async function screenshot() {
  try {
    status(L.shotbusy);
    const t = await devCmd("capture", s => /\r\nend\r\n/.test(s), 30000);
    const m = /capture (\d+) (\d+)\r\n([\s\S]*?)\r\nend/.exec(t);
    if (!m) throw new Error(L.nodata);
    const w = +m[1], h = +m[2], img = new ImageData(w, h), d = img.data, hex = m[3].replace(/\s+/g, "");
    let p = 0;
    for (let i = 0; i + 6 <= hex.length && p < w * h; i += 6) {
      const c = parseInt(hex.substr(i, 4), 16), n = parseInt(hex.substr(i + 4, 2), 16) + 1;
      const R = (c >> 11) << 3 | (c >> 13), G = ((c >> 5) & 63) << 2 | ((c >> 9) & 3), B = (c & 31) << 3 | ((c >> 2) & 7);
      for (let k = 0; k < n && p < w * h; k++, p++) { d[p * 4] = R; d[p * 4 + 1] = G; d[p * 4 + 2] = B; d[p * 4 + 3] = 255; }
    }
    const cv = document.createElement("canvas"); cv.width = w; cv.height = h; cv.getContext("2d").putImageData(img, 0, 0);
    cv.style.maxWidth = "480px";
    const stamp = new Date().toISOString().slice(0, 19).replace(/[:T]/g, "-");
    toolCard(L.shot, cv, [[L.png, () => cv.toBlob(b => download(`NanoVNA_Bildschirm_${stamp}.png`, b))]]);
    status(L.shotok);
  } catch (e) { status(L.error + e.message, true); }
}

// ---- live: scan the range again and again ----
let liveOn = false, liveCv = null;
function liveStop() { liveOn = false; $("live").textContent = L.livestart; }
async function liveToggle() {
  if (liveOn) { liveStop(); status(L.liveoff); return; }
  const f0 = Math.round(parseFloat($("lf0").value) * 1e6), f1 = Math.round(parseFloat($("lf1").value) * 1e6), n = +$("lpts").value;
  if (!(f0 >= 50000 && f1 <= 1300000000 && f1 > f0)) { status(L.rangebad, true); return; }
  liveOn = true; $("live").textContent = L.livestop; status(L.liveon);
  liveCv = document.createElement("canvas");
  let last = null;
  toolCard(L.live, liveCv, [[L.png, () => liveCv.toBlob(b => download(`NanoVNA_live_${mhz(f0)}-${mhz(f1)}.png`, b))],
                            [L.csv, () => last && download(`NanoVNA_live_${mhz(f0)}-${mhz(f1)}.csv`, csv(last))]]);
  while (liveOn && dev.port) {
    try {
      const t = await devCmd(`scan ${f0} ${f1} ${n} 3`, prompted, 30000);
      const g = [];
      for (const line of t.split(/\r?\n/)) { const p = line.trim().split(/\s+/); if (p.length === 3 && /^\d+$/.test(p[0])) g.push([+p[1], +p[2]]); }
      if (g.length !== n) continue;
      const r = { live: true, seq: 0, n, f0, f1, g, call: "", band: `${mhz(f0)}–${mhz(f1)} MHz`, name: "" };
      let bi = 0, bs = 1e9; for (let i = 0; i < n; i++) { const s = point(r, i).swr; if (s < bs) { bs = s; bi = i; } }
      r.swr = bs; r.fdip = freq(r, bi); last = r;
      draw(r, liveCv);
    } catch (e) { status(L.error + e.message, true); liveStop(); }
  }
}

// ---- files ----
function download(nameStr, blob) {
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = nameStr; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
}
function csv(r) {
  let t = "Frequenz_Hz;SWR;R_Ohm;X_Ohm;Rueckflussdaempfung_dB\r\n";
  for (let i = 0; i < r.n; i++) { const p = point(r, i); t += [Math.round(p.f), p.swr.toFixed(3), p.R.toFixed(2), p.X.toFixed(2), p.rl.toFixed(2)].join(";").replace(/\./g, ",") + "\r\n"; }
  return new Blob([t], { type: "text/csv" });
}
function s1p(r) {
  let t = `! NanoVNA-F DipStick DM5CQ, ${L.measurement} ${r.seq}, ${r.call} ${r.band} ${r.name || ""}\n# Hz S RI R 50\n`;
  for (let i = 0; i < r.n; i++) t += `${Math.round(freq(r, i))} ${r.g[i][0].toFixed(6)} ${r.g[i][1].toFixed(6)}\n`;
  return new Blob([t], { type: "text/plain" });
}

// ---- page ----
function toolCard(head, cv, buttons) {
  const card = document.createElement("div"); card.className = "card tool";
  card.innerHTML = `<h2>${head}</h2>`; card.appendChild(cv);
  const row = document.createElement("div"); row.className = "row";
  for (const [t, f] of buttons) { const x = document.createElement("button"); x.textContent = t; x.className = "sec"; x.onclick = f; row.appendChild(x); }
  card.appendChild(row);
  const tools = $("tools"); tools.insertBefore(card, tools.firstChild);
  card.scrollIntoView({ behavior: "smooth", block: "start" });
}
const selected = () => records.filter(r => r.sel);
function render() {
  const list = $("list"); list.innerHTML = "";
  for (const id of ["allpng", "compare", "report"]) $(id).disabled = !records.length;
  for (const r of records) {
    const card = document.createElement("div"); card.className = "card";
    card.innerHTML = `<h2><input type="checkbox" title="${L.select}"> ${L.measurement} ${r.seq} · ${title(r)} · SWR ${r.swr.toFixed(2)}</h2>
      <div class="meta">${r.call ? r.call + " · " : ""}${r.name ? r.band + " · " : ""}${mhz(r.f0)} ${L.to2} ${mhz(r.f1)} MHz · ${r.n} ${L.pts} · ${L.saved} ${r.saved}${r.old ? " · " + L.old : ""}</div>`;
    const box = card.querySelector("input"); box.checked = !!r.sel; box.onchange = () => { r.sel = box.checked; };
    const cv = document.createElement("canvas"); card.appendChild(cv); draw(r, cv); r.cv = cv;
    const row = document.createElement("div"); row.className = "row";
    const b = (t, f, sec) => { const x = document.createElement("button"); x.textContent = t; if (sec) x.className = "sec"; x.onclick = f; row.appendChild(x); };
    b(L.png, () => cv.toBlob(bl => download(name(r) + ".png", bl)));
    b(L.csv, () => download(name(r) + ".csv", csv(r)), true);
    b(L.s1p, () => download(name(r) + ".s1p", s1p(r)), true);
    card.appendChild(row); list.appendChild(card);
  }
}

$("connect").onclick = connect;
$("read").onclick = readSaved;
$("shot").onclick = screenshot;
$("live").onclick = liveToggle;
$("file").onchange = async e => { const f = e.target.files[0]; if (f) parseDump(await f.text()); };
$("allpng").onclick = async () => {
  for (const r of records) { await new Promise(res => r.cv.toBlob(bl => { download(name(r) + ".png", bl); res(); })); await sleep(400); }
};
$("compare").onclick = () => {
  const s = selected(); if (s.length < 2) { status(L.pick2, true); return; }
  const cv = document.createElement("canvas"); drawCompare(s, cv);
  toolCard(L.cmptitle, cv, [[L.png, () => cv.toBlob(b => download(`Vergleich_${s.map(r => r.seq).join("_")}.png`, b))]]);
};
$("report").onclick = () => { const s = selected(); if (!s.length) { status(L.pick1, true); return; } report(s); };
window.dm5cq = { parseDump, draw, drawCompare, records: () => records };
</script>
</body>
</html>
'''

PAGE = PAGE.replace("PAGE_VERSION", "V1.0-DM5CQ-RC12")   # shown in the header: which page is open
for lang, fn in (("de", "messungen.html"), ("en", "measurements.html")):
    L = dict(T[lang])
    out = PAGE
    for k, v in L.items():
        if isinstance(v, str): out = out.replace("@" + k + "@", v)
    out = out.replace("@json@", json.dumps({k: L[k] for k in L}, ensure_ascii=False))
    assert "@" not in out.replace("@ ${", "").replace('"@"', ""), [l for l in out.splitlines() if "@" in l and "@ $" not in l][:3]
    open(os.path.join(HERE, fn), "w").write(out)
print("ok")
