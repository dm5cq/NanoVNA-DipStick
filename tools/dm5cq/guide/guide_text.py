# Texts for make_guide.py: German and English
FW = "V1.0-DM5CQ"
RF_ROWS = [["1 MHz", "49632", "7408", "&lt; 300"], ["10 MHz", "49094", "7312", "&lt; 300"], ["145 MHz", "36404", "5490", "&lt; 300"],
           ["435 MHz", "36520", "4041", "&lt; 300"], ["900 MHz", "30657", "2220", "&lt; 300"], ["1296 MHz", "31122", "1085", "&lt; 300"]]

DE = dict(
  title="NanoVNA-F · DipStick DM5CQ",
  subtitle=f"Test-Checkliste und Kurzanleitung · Firmware {FW} · für den originalen NanoVNA-F (Deepelec, HW 2.2)",
  subject="Test-Checkliste und Kurzanleitung", head=f"NanoVNA-F · DipStick DM5CQ · {FW} · Test-Checkliste",
  foot="Stefan J. Kaiser DM5CQ / OE8KKS · github.com/dm5cq/NanoVNA-DipStick · Branch nanovna-f-dm5cq", page="Seite",
  fields=[("Gerät / HW", "Serien-Nr."), ("Firmware", "Datum"), ("Rufzeichen", "Geprüft von")],
  need_h="Das wird gebraucht",
  need=["Kalibrier-Satz: <b>OPEN</b>, <b>SHORT</b>, <b>LOAD 50 Ω</b> (SMA)",
        "kurzes Kabel SMA–SMA für <b>THRU</b> (PORT 1 › PORT 2)",
        "die Antenne oder das Teil, das gemessen werden soll, mit seinem Kabel",
        "USB-Kabel und PC mit <b>Chrome</b> oder <b>Edge</b> (für Messungen und Startbild)",
        "Akku geladen; Gerät 5 Minuten eingeschaltet lassen, bevor kalibriert wird"],
  fw_h="Firmware aufspielen",
  fw=["Datei <b>NanoVNA-F_DipStick-V1.0-DM5CQ.bin</b> in <b>update.bin</b> umbenennen.",
      "<b>Mittlere Taste</b> halten und einschalten: das Gerät erscheint am PC als Laufwerk.",
      "<b>update.bin</b> auf das Laufwerk kopieren, dann aus- und wieder einschalten.",
      "Kalibrierungen und Einstellungen bleiben erhalten. Zurück zur Original-Firmware: genauso mit der update.bin von Deepelec."],
  cal_h="Kurzanleitung 1 · Zuerst kalibrieren",
  cal_intro="Ohne Kalibrierung stimmen SWR und Impedanz nicht. Kalibrieren Sie <b>dort, wo später gemessen wird</b>: "
            "am Ende des Kabels, an das die Antenne kommt. Neu kalibrieren, wenn Kabel, Adapter oder Frequenzbereich wechseln.",
  cal=["<b>MENU</b> › <b>Calibrate</b> › Bereich wählen: <b>HF all</b>, <b>VHF / UHF</b>, <b>LoRa / 33cm</b>, <b>1 to 1.3 GHz</b> oder <b>This band only</b> (genauer).",
       "<b>OPEN</b> an PORT 1 (bzw. ans Kabelende) › <b>MEASURE</b> (oder auf den Schritt tippen).",
       "<b>SHORT</b> › <b>MEASURE</b>, dann <b>LOAD 50 Ω</b> › <b>MEASURE</b>. Steckt das falsche Teil, warnt das Gerät.",
       "Nur für PORT 2 (Dämpfung, Filter, Mantelwellensperre): <b>THRU</b> – kurzes Kabel PORT 1 › PORT 2 › <b>MEASURE</b>. Sonst <b>BACK</b>.",
       "Kontrolle: LOAD wieder anstecken › <b>Antenna Check</b> zeigt SWR ca. <b>1.00 – 1.05</b> in Grün."],
  cal_caps=["Bereich wählen", "OPEN anstecken", "THRU (optional)", "fertig"],
  cal_tips_h="Tipps",
  cal_tips="Stecker fest, aber nicht mit Gewalt anziehen. Während der Messung Kabel nicht bewegen. "
           "Eine Kalibrierung gilt nur für ihren Bereich: in der Statusleiste steht <b>CAL OK</b>, sonst <b>NO CAL</b>. "
           "Fünf Kalibrierungen werden gespeichert; beim Bandwechsel nimmt das Gerät die passende.",
  meas_h="Kurzanleitung 2 · Messen",
  ac_h="Antenna Check – die Antenne auf einen Blick",
  ac="<b>MENU</b> › <b>Antenna Check</b>, Band mit <b>BAND</b> oder den Pfeiltasten. Groß: das <b>SWR am TARGET</b> (Ihre Betriebsfrequenz) "
     "mit Bewertung. Darunter <b>BEST SWR</b> und wo es liegt, <b>2:1 WIDTH</b>, die Bandgrenzen und unten die Kurve.",
  ac2="<b>TARGET</b> antippen, um eine Frequenz einzutippen; <b>MODE</b> (CW, SSB, FM …) setzt sie auf den Teil des Bandes. "
      "Der Hinweis <b>SHORTEN</b> / <b>LENGTHEN</b> sagt, um wie viel Prozent der Strahler kürzer oder länger muss; "
      "darunter die Länge zum Kürzen/Verlängern für den Antennen-Typ aus Settings › <b>Antenna trim</b> (Dipol: je Ende). Oben in der Kurve: der Bandplan "
      "(CW, DIGI, SSB, FM, SAT, Region 1); die <b>Cyan-Linie</b> ist Ihr TARGET, die <b>Magenta-Linie</b> das beste SWR.",
  ac_cap="Antenna Check, 20 m",
  swr_h3="Die SWR-Farben",
  swr_h=["", "SWR", "Anzeige", "Bedeutung"],
  swr_rows=[("grün", "GOOD", "sehr gut angepasst, sofort nutzbar"), ("blau", "OK", "brauchbar; im Thema AMBER gelb"),
            ("orange", "HIGH", "nur mit Tuner; Antenne nachstimmen"), ("rot", "BAD", "nicht senden – Antenne, Kabel, Stecker prüfen")],
  tune_h="Tune Mode – abstimmen ohne hinzusehen",
  tune="<b>MENU</b> › <b>Tune Mode</b>: eine Frequenz, laufend gemessen. <b>–</b> / <b>+</b> verstellen; <b>gedrückt halten</b> wird nach 2 und 4 s schneller. "
       "<b>STEP</b> wählt die Schrittweite, <b>FREQ</b> zum Eintippen. Settings › <b>Tune beep</b>: <b>Best</b> piept bei jedem neuen besten SWR, "
       "<b>Pitch</b> gibt nach jeder Messung einen Ton – je höher, desto besser das SWR; <b>Off</b> aus.",
  chart_h="SWR Chart, Smith, R + jX",
  chart="<b>MENU</b> › <b>SWR Chart</b>: Kurve mit Marker (Tasten oder Antippen). Mitteltaste: nächste Darstellung (Smith, R + jX). "
        "Die Kurve hat die Farben aus der Tabelle oben.",
  tune_cap="Tune Mode",
  p2_h="PORT 2 – Dämpfung, Filter, Mantelwellensperre",
  p2="Braucht den <b>THRU</b>-Schritt der Kalibrierung. <b>MENU</b> › <b>Advanced</b> › <b>Loss / Gain</b>: Kabel- oder Filter-Dämpfung in dB. "
     "<b>Filter Check</b> zeigt, was das Filter durchlässt und wie stark es andere Bänder sperrt. "
     "<b>Nur bis 1 GHz:</b> Ab 1 GHz (23 cm, ADS-B 1090) misst PORT 2 an diesem Gerät nicht. Dort gibt es keinen THRU-Schritt, "
     "und Loss / Gain und Filter Check zeigen „Not above 1 GHz“. SWR, Smith und R+jX an PORT 1 gehen dort normal.",
  p2b="<b>Choke Check</b> (Mantelwellensperre): die Drossel zwischen PORT 1 und PORT 2, je Band wird die Sperrwirkung bewertet – 30 dB oder mehr ist gut.",
  p2_cap="Loss / Gain, 40-m-Filter",
  save_h="Speichern und am PC ansehen",
  save="Im <b>Antenna Check</b> <b>SAVE</b> drücken: die Messung landet in <b>Saved Results</b> (zum Vergleichen) und mit allen Punkten "
       "im Messungs-Speicher (die letzten 50); danach einen <b>Namen</b> eintippen (z. B. DIPOL-GARTEN) oder <b>SKIP</b>. "
       "Am PC <b>messungen.html</b> in Chrome/Edge › <b>Mit NanoVNA verbinden</b> › COM-Port. Jede Messung als <b>PNG</b>, <b>CSV</b> oder <b>.s1p</b>; "
       "Haken setzen › <b>vergleichen</b> oder <b>Bericht drucken / als PDF</b>; dazu <b>Live-Ansicht</b> und <b>Bildschirmfoto</b> vom Gerät.",
  extra_h="Weitere Einstellungen (Settings)",
  extra=["<b>Theme</b>: DT, NIGHT (rot, für die Nacht), DAY, PHOSPHOR, CB SAFE, <b>CONTRAST</b>, <b>AMBER</b>",
         "<b>Brightness</b> 25–100 % · <b>Dim after</b> 1, 2, 5, 10 min oder nie",
         "<b>Call sign</b>: Rufzeichen über die Bildschirm-Tastatur · <b>Tune beep</b> Best / Pitch / Off",
         "<b>RF check</b>: Empfänger-Pegel, ZF, Temperatur, Akku, USB · <b>Startbild</b>: am PC mit <b>bootbild.html</b>",
         "Ladeanzeige: <b>83%+</b> in Grün = lädt; unter 15 % rot mit Ton. <b>RE-CAL</b> statt CAL OK: 10 °C wärmer/kälter als beim Kalibrieren – neu kalibrieren.",
         "Kabel-Check in <b>Meter</b>; <b>DATASHEET 146 MHz</b> zeigt zum Vergleich die Dämpfung laut Hersteller. <b>NanoVNA-Saver</b>: bis höchstens <b>1,3 GHz</b>."],
  cl_h="Test-Checkliste",
  cl_intro="Der Reihe nach abarbeiten. <b>OK</b> oder <b>Fehler</b> ankreuzen und bei Fehlern kurz notieren, was zu sehen war.",
  cl_head=["Nr.", "Test – so geht's", "Erwartet", "OK", "Fehler", "Notiz"],
  checks=[
    ("A · Start und Anzeige", [
      ("A1", "Firmware aufgespielt, normal einschalten (ohne Taste)", f"Startbild (falls geladen), Rufzeichen, „DipStick“, {FW}, Signal check"),
      ("A2", "Settings › Theme durchschalten", "7 Themen, alles gut lesbar"),
      ("A3", "Settings › Brightness", "25 / 50 / 75 / 100 % sichtbar"),
      ("A4", "Settings › Dim after: 1 min; 1 Minute nichts drücken", "Bildschirm dunkel; erster Druck weckt nur"),
      ("A5", "Settings › Call sign eintippen, SAVE, neu starten", "Rufzeichen groß beim Start und im Hauptmenü")]),
    ("B · Kalibrieren", [
      ("B1", "Calibrate › HF all: OPEN, SHORT, LOAD", "jeder Schritt „done“, danach CAL OK"),
      ("B2", "LOAD anstecken › Antenna Check", "SWR ca. 1.00–1.05, grün, GOOD"),
      ("B3", "THRU-Schritt: kurzes Kabel PORT 1 › PORT 2", "THRU „done“"),
      ("B4", "Calibrate › LoRa/33cm mit THRU; dann THRU ohne Kabel; dann Calibrate › 1 to 1.3 GHz", "mit Kabel „done“; ohne Kabel „no signal“; 1–1,3 GHz endet nach LOAD, kein THRU"),
      ("B5", "Nach dem Kalibrieren aus- und wieder einschalten", "Statuszeile „CAL OK“, kein „RE-CAL“")]),
    ("C · Empfänger (Settings › RF check)", [
      ("C1", "PORT 1 offen", "Werte wie Referenz-Tabelle (etwa ±20 %)"),
      ("C2", "50-Ω-Last an PORT 1 › REDO", "PORT deutlich kleiner (unter ca. 300)"),
      ("C3", "Zeile IF", "5000 Hz (±20 Hz)"),
      ("C4", "Kabel PORT 1 › PORT 2 › REDO, Zeilen P2", "mit Kabel über 10000, ohne Kabel unter 300 (alle 6)")]),
    ("D · Messen", [
      ("D1", "Antenne an › Antenna Check › Band wählen", "Kurve, BEST SWR, Farbe passt zur Tabelle"),
      ("D2", "SWR-Farben: Last, offen, Antenne", "grün / blau / orange / rot wie in der Tabelle"),
      ("D3", "Tune Mode: + auf dem Bildschirm gedrückt halten", "Frequenz läuft, nach 2 s und 4 s schneller"),
      ("D4", "Tune Mode: Antenne oder Tuner verstellen", "Piepton bei jedem neuen besten SWR"),
      ("D5", "SWR Chart: Marker bewegen, Mitteltaste", "Werte inkl. |Z| und Phase; Smith und R + jX"),
      ("D6", "Multi-band Scan: SCAN, dann linke Taste (VHF/UHF) und SCAN", "HF 160–10 m, dann 6 m, 4 m, 2 m, 70 cm, 23 cm mit SWR und Frequenz"),
      ("D7", "Band › Other services: Freenet, PMR446, LPD 433 wählen", "Antenna Check misst im jeweiligen Bereich"),
      ("D8", "Cable Check › COAX: z. B. Aircell 7 wählen", "16 Kabel in 2 Spalten; VF 0.85; Länge in m; DATASHEET-Zeile"),
      ("D9", "Antenna Check 20 m; Settings › Antenna trim wechseln", "Bandplan, Cyan-TARGET; „~… cm each end“ / „radiator“ …"),
      ("D10", "Settings › Tune beep auf Pitch, Tune Mode", "Ton nach jeder Messung, höher bei besserem SWR"),
      ("D11", "SWR Chart › CHART bis R + jX, Themen wechseln", "Gitter gut sichtbar; R und X verschiedene Farben"),
      ("D12", "Loss / Gain und Filter Check auf 23 cm", "„Not above 1 GHz“, nur BACK"),
        ("D13", "Aus- und einschalten, THRU-Kabel stecken, direkt PMR446 Loss / Gain", "etwa 0 dB (nicht „at least 60 dB“)")]),
    ("E · PORT 2", [
      ("E1", "Advanced › Loss / Gain mit THRU-Kabel", "ca. 0 dB (±0,5 dB)"),
      ("E2", "THRU-Kabel abziehen", "−40 dB oder weniger"),
      ("E3", "Filter Check mit einem Filter (optional)", "Durchlass und Sperrdämpfung plausibel"),
      ("E4", "Choke Check mit einer Drossel (optional)", "Bewertung je Band")]),
    ("F · Speichern und PC", [
      ("F1", "Antenna Check › SAVE, Namen eintippen, SAVE", "kurze neue Messung, dann Saved Results mit Namen"),
      ("F2", "PC: messungen.html › Mit NanoVNA verbinden", "Messung als Bild; PNG, CSV, .s1p speicherbar"),
      ("F3", "PC: bootbild.html › Bild ins Gerät laden › neu starten", "eigenes Startbild erscheint"),
      ("F4", "PC: bootbild.html › Startbild löschen › neu starten", "normaler Startbildschirm"),
      ("F5", "PC: messungen.html › zwei Haken › Ausgewählte vergleichen", "beide Kurven in einem Bild"),
      ("F6", "PC: Bericht drucken / als PDF", "Tabelle und Bilder; als PDF speicherbar"),
      ("F7", "PC: Live-Ansicht, Bereich eingeben, Live starten", "Kurve läuft mit; Live anhalten geht"),
      ("F8", "PC: Bildschirmfoto vom Gerät", "Bild wie auf dem Display")]),
    ("G · USB und Akku", [
      ("G1", "USB an den PC, Port öffnen (z. B. messungen.html)", "COM-Port; RF check: USB CONNECTED"),
      ("G2", "USB-Kabel ab › RF check › REDO", "„no cable / no PC“"),
      ("G3", "Ladegerät an", "Akku-Anzeige mit „+“ in Grün"),
      ("G4", "Ladegerät ab, 30 s warten", "„+“ verschwindet"),
      ("G5", "NanoVNA-Saver verbinden, Sweep bis 1,3 GHz", "erkannt als NanoVNA-F; S11 und S21 kommen (S21 nur bis 1 GHz verlässlich)")]),
  ],
  rf_h="Referenzwerte RF check (DM5CQ, HW 2.2, PORT 1 offen)",
  rf_intro="Rohwerte des Empfängers. Jedes Gerät weicht etwas ab; wichtig sind die Größenordnung und dass PORT mit 50-Ω-Last deutlich fällt.",
  rf_head=["Frequenz", "REF (Referenz)", "PORT offen (Referenz)", "PORT mit Last (erwartet)", "Ihr PORT offen", "Ihr PORT Last"],
  rf_rows=RF_ROWS,
  sum_h="Ergebnis",
  sum_rows=[("Gesamtergebnis", "GO", "NO-GO – siehe Notizen")],
  sum_sign="Datum / Unterschrift",
  pr_h="Mess-Protokoll",
  pr_intro="Für die eigenen Antennen: nach dem Kalibrieren messen, mit SAVE speichern und hier eintragen. "
           "Die Nummer aus Saved Results hilft, die Messung später am PC wiederzufinden.",
  pr_head=["Datum", "Antenne / Teil", "Band", "Nr.", "Bestes SWR @ MHz", "2:1-Breite", "Bemerkung"],
  src_h="Quellen und Dank",
  src=["DipStick: github.com/HamRadioDude/NanoVNA-DipStick (HamRadioDude) · EasyVNA-TNG: github.com/AlpineRadioWaves/EasyVNA (OE4JHW)",
       "EasyVNA-TNG-F: github.com/dm5cq/NanoVNA-N_2_EaesyVVA-TNG · Original-Firmware: github.com/flyoob/NanoVNA-F (BH5HNU / Deepelec)",
       "Diese Firmware ist ein Fork für die eigene Hardware. Nutzung auf eigene Verantwortung, nicht kommerziell."],
)

EN = dict(
  title="NanoVNA-F · DipStick DM5CQ",
  subtitle=f"Test checklist and quick guide · firmware {FW} · for the original NanoVNA-F (Deepelec, HW 2.2)",
  subject="Test checklist and quick guide", head=f"NanoVNA-F · DipStick DM5CQ · {FW} · test checklist",
  foot="Stefan J. Kaiser DM5CQ / OE8KKS · github.com/dm5cq/NanoVNA-DipStick · branch nanovna-f-dm5cq", page="Page",
  fields=[("Unit / HW", "Serial no."), ("Firmware", "Date"), ("Call sign", "Tested by")],
  need_h="What you need",
  need=["calibration kit: <b>OPEN</b>, <b>SHORT</b>, <b>LOAD 50 Ω</b> (SMA)",
        "a short SMA–SMA cable for <b>THRU</b> (PORT 1 › PORT 2)",
        "the antenna or part to be measured, with its cable",
        "USB cable and a PC with <b>Chrome</b> or <b>Edge</b> (for measurements and the start picture)",
        "a charged battery; leave the unit on for 5 minutes before calibrating"],
  fw_h="Installing the firmware",
  fw=["Rename <b>NanoVNA-F_DipStick-V1.0-DM5CQ.bin</b> to <b>update.bin</b>.",
      "Hold the <b>middle key</b> and switch on: the unit shows up on the PC as a drive.",
      "Copy <b>update.bin</b> to the drive, then switch off and on again.",
      "Calibrations and settings are kept. Back to the stock firmware: the same with Deepelec's update.bin."],
  cal_h="Quick guide 1 · Calibrate first",
  cal_intro="Without a calibration, SWR and impedance are not right. Calibrate <b>where you will measure</b>: at the end of "
            "the cable the antenna connects to. Calibrate again when the cable, an adapter or the frequency range changes.",
  cal=["<b>MENU</b> › <b>Calibrate</b> › pick a range: <b>HF all</b>, <b>VHF / UHF</b>, <b>LoRa / 33cm</b>, <b>1 to 1.3 GHz</b> or <b>This band only</b> (more exact).",
       "<b>OPEN</b> on PORT 1 (or the cable end) › <b>MEASURE</b> (or tap the step).",
       "<b>SHORT</b> › <b>MEASURE</b>, then <b>LOAD 50 Ω</b> › <b>MEASURE</b>. If the wrong part is on, the unit warns.",
       "For PORT 2 only (loss, filters, chokes): <b>THRU</b> – short cable PORT 1 › PORT 2 › <b>MEASURE</b>. Otherwise <b>BACK</b>.",
       "Check: put the LOAD back on › <b>Antenna Check</b> shows SWR about <b>1.00 – 1.05</b> in green."],
  cal_caps=["pick a range", "OPEN on", "THRU (optional)", "done"],
  cal_tips_h="Tips",
  cal_tips="Tighten connectors firmly, not with force. Do not move cables while measuring. "
           "A calibration is good for its own range only: the status bar says <b>CAL OK</b>, otherwise <b>NO CAL</b>. "
           "Five calibrations are kept; when you change band the unit picks the one that fits.",
  meas_h="Quick guide 2 · Measuring",
  ac_h="Antenna Check – the antenna at a glance",
  ac="<b>MENU</b> › <b>Antenna Check</b>, pick the band with <b>BAND</b> or the arrow keys. Big: the <b>SWR at your TARGET</b> (your operating "
     "frequency) with its rating. Below: <b>BEST SWR</b> and where it is, <b>2:1 WIDTH</b>, the band edges and the curve.",
  ac2="Tap <b>TARGET</b> to type a frequency; <b>MODE</b> (CW, SSB, FM …) puts it into that part of the band. "
      "The <b>SHORTEN</b> / <b>LENGTHEN</b> hint says by how many percent the element should change; "
      "below it the length to cut or add for the antenna type in Settings › <b>Antenna trim</b> (a dipole: each end). At the top of the graph: the "
      "band plan (CW, DIGI, SSB, FM, SAT, Region 1); the <b>cyan line</b> is your TARGET, the <b>magenta line</b> the best SWR.",
  ac_cap="Antenna Check, 20 m",
  swr_h3="The SWR colours",
  swr_h=["", "SWR", "Shown as", "Meaning"],
  swr_rows=[("green", "GOOD", "very well matched, ready to use"), ("blue", "OK", "usable; yellow in the AMBER theme"),
            ("orange", "HIGH", "only with a tuner; retune the antenna"), ("red", "BAD", "do not transmit – check antenna, cable, connectors")],
  tune_h="Tune Mode – tuning without looking",
  tune="<b>MENU</b> › <b>Tune Mode</b>: one frequency, measured live. <b>–</b> / <b>+</b> move it; <b>held down</b> it speeds up after 2 and 4 s. "
       "<b>STEP</b> sets the step, <b>FREQ</b> to type one. Settings › <b>Tune beep</b>: <b>Best</b> beeps at each new best SWR, "
       "<b>Pitch</b> gives a tone after every sweep – the higher, the better the SWR; <b>Off</b>.",
  chart_h="SWR Chart, Smith, R + jX",
  chart="<b>MENU</b> › <b>SWR Chart</b>: the curve with a marker (keys or tap). Middle key: next view (Smith, R + jX). "
        "The curve has the colours of the table above.",
  tune_cap="Tune Mode",
  p2_h="PORT 2 – loss, filters, chokes",
  p2="Needs the <b>THRU</b> step of the calibration. <b>MENU</b> › <b>Advanced</b> › <b>Loss / Gain</b>: loss of a cable or filter in dB. "
     "<b>Filter Check</b> shows what a filter passes and how well it blocks other bands. "
     "<b>Up to 1 GHz only:</b> from 1 GHz up (23 cm, ADS-B 1090) PORT 2 does not measure on this unit. There is no THRU step there, "
     "and Loss / Gain and Filter Check show “Not above 1 GHz”. SWR, Smith and R+jX on PORT 1 work as usual.",
  p2b="<b>Choke Check</b>: the choke between PORT 1 and PORT 2; each band gets a rating – 30 dB or more is good.",
  p2_cap="Loss / Gain, 40 m filter",
  save_h="Saving and viewing on the PC",
  save="Press <b>SAVE</b> in <b>Antenna Check</b>: the measurement goes to <b>Saved Results</b> (for comparing) and, with all its points, "
       "to the measurement log (the last 50); then type a <b>name</b> (e.g. DIPOLE-GARDEN) or press <b>SKIP</b>. "
       "On the PC open <b>measurements.html</b> in Chrome/Edge › <b>Connect to the NanoVNA</b> › serial port. Each as <b>PNG</b>, <b>CSV</b> or <b>.s1p</b>; "
       "tick some › <b>compare</b> or <b>print report / save as PDF</b>; also <b>live view</b> and a <b>screenshot</b> of the unit.",
  extra_h="More settings (Settings)",
  extra=["<b>Theme</b>: DT, NIGHT (red, for the night), DAY, PHOSPHOR, CB SAFE, <b>CONTRAST</b>, <b>AMBER</b>",
         "<b>Brightness</b> 25–100 % · <b>Dim after</b> 1, 2, 5, 10 min or never",
         "<b>Call sign</b>: typed on the on-screen keyboard · <b>Tune beep</b> Best / Pitch / Off",
         "<b>RF check</b>: receiver levels, IF, temperature, battery, USB · <b>start picture</b>: on the PC with <b>bootimage.html</b>",
         "Charge mark: <b>83%+</b> in green = charging; under 15 % red with a tone. <b>RE-CAL</b> instead of CAL OK: 10 °C warmer/colder than at calibration – calibrate again.",
         "Cable Check in <b>metres</b>; <b>DATASHEET 146 MHz</b> shows the maker's loss to compare. <b>NanoVNA-Saver</b>: <b>1.3 GHz</b> at most."],
  cl_h="Test checklist",
  cl_intro="Work through it in order. Tick <b>OK</b> or <b>Fail</b>, and for a failure note briefly what you saw.",
  cl_head=["No.", "Test – how", "Expected", "OK", "Fail", "Note"],
  checks=[
    ("A · Start and display", [
      ("A1", "Firmware installed, switch on normally (no key)", f"start picture (if loaded), call sign, “DipStick”, {FW}, signal check"),
      ("A2", "Settings › Theme, step through", "7 themes, all easy to read"),
      ("A3", "Settings › Brightness", "25 / 50 / 75 / 100 % visible"),
      ("A4", "Settings › Dim after: 1 min; touch nothing for a minute", "screen dims; the first press only wakes it"),
      ("A5", "Settings › Call sign, type it, SAVE, restart", "call sign big at start and on the main menu")]),
    ("B · Calibration", [
      ("B1", "Calibrate › HF all: OPEN, SHORT, LOAD", "each step “done”, then CAL OK"),
      ("B2", "LOAD on › Antenna Check", "SWR about 1.00–1.05, green, GOOD"),
      ("B3", "THRU step: short cable PORT 1 › PORT 2", "THRU “done”"),
      ("B4", "Calibrate › LoRa/33cm with THRU; then THRU without cable; then Calibrate › 1 to 1.3 GHz", "with cable “done”; without “no signal”; 1–1.3 GHz ends after LOAD, no THRU"),
      ("B5", "After calibrating, switch off and on again", "status line “CAL OK”, no “RE-CAL”")]),
    ("C · Receiver (Settings › RF check)", [
      ("C1", "PORT 1 open", "values as in the reference table (about ±20 %)"),
      ("C2", "50 Ω load on PORT 1 › REDO", "PORT much lower (under about 300)"),
      ("C3", "IF line", "5000 Hz (±20 Hz)"),
      ("C4", "Cable PORT 1 › PORT 2 › REDO, P2 rows", "over 10000 with the cable, under 300 without (all 6)")]),
    ("D · Measuring", [
      ("D1", "Antenna on › Antenna Check › pick the band", "curve, BEST SWR, colour as in the table"),
      ("D2", "SWR colours: load, open, antenna", "green / blue / orange / red as in the table"),
      ("D3", "Tune Mode: hold + on the screen", "frequency moves, faster after 2 s and 4 s"),
      ("D4", "Tune Mode: adjust antenna or tuner", "a beep at each new best SWR"),
      ("D5", "SWR Chart: move the marker, middle key", "values incl. |Z| and phase; Smith and R + jX"),
      ("D6", "Multi-band Scan: SCAN, then left key (VHF/UHF) and SCAN", "HF 160–10 m, then 6 m, 4 m, 2 m, 70 cm, 23 cm with SWR and frequency"),
      ("D7", "Band › Other services: pick Freenet, PMR446, LPD 433", "Antenna Check measures in that range"),
      ("D8", "Cable Check › COAX: pick e.g. Aircell 7", "16 cables in 2 columns; VF 0.85; length in m; DATASHEET row"),
      ("D9", "Antenna Check 20 m; change Settings › Antenna trim", "band plan, cyan TARGET; “~… cm each end” / “radiator” …"),
      ("D10", "Settings › Tune beep to Pitch, Tune Mode", "a tone after every sweep, higher for a better SWR"),
      ("D11", "SWR Chart › CHART to R + jX, change themes", "grid easy to see; R and X in different colours"),
      ("D12", "Loss / Gain and Filter Check on 23 cm", "“Not above 1 GHz”, BACK only"),
        ("D13", "Switch off and on, THRU cable on, straight to PMR446 Loss / Gain", "about 0 dB (not “at least 60 dB”)")]),
    ("E · PORT 2", [
      ("E1", "Advanced › Loss / Gain with the THRU cable", "about 0 dB (±0.5 dB)"),
      ("E2", "THRU cable off", "−40 dB or less"),
      ("E3", "Filter Check with a filter (optional)", "pass band and rejection plausible"),
      ("E4", "Choke Check with a choke (optional)", "a rating for each band")]),
    ("F · Saving and PC", [
      ("F1", "Antenna Check › SAVE, type a name, SAVE", "a short new sweep, then Saved Results with the name"),
      ("F2", "PC: measurements.html › Connect", "measurement as a picture; PNG, CSV, .s1p can be saved"),
      ("F3", "PC: bootimage.html › Load into the unit › restart", "your start picture shows"),
      ("F4", "PC: bootimage.html › Remove the start picture › restart", "the usual start screen"),
      ("F5", "PC: measurements.html › tick two › Compare selected", "both curves in one picture"),
      ("F6", "PC: Print report / save as PDF", "table and pictures; can be saved as PDF"),
      ("F7", "PC: live view, enter a range, Start live", "the curve follows; Stop live works"),
      ("F8", "PC: Screenshot of the unit", "a picture as on the display")]),
    ("G · USB and battery", [
      ("G1", "USB to the PC, open the port (e.g. measurements.html)", "serial port; RF check: USB CONNECTED"),
      ("G2", "USB cable off › RF check › REDO", "“no cable / no PC”"),
      ("G3", "Charger on", "battery shown with “+” in green"),
      ("G4", "Charger off, wait 30 s", "“+” goes away"),
      ("G5", "NanoVNA-Saver: connect, sweep up to 1.3 GHz", "seen as NanoVNA-F; S11 and S21 come in (S21 reliable up to 1 GHz only)")]),
  ],
  rf_h="RF check reference values (DM5CQ, HW 2.2, PORT 1 open)",
  rf_intro="Raw receiver values. Every unit differs a little; what matters is the order of magnitude, and that PORT drops clearly with a 50 Ω load.",
  rf_head=["Frequency", "REF (reference)", "PORT open (reference)", "PORT with load (expected)", "Your PORT open", "Your PORT load"],
  rf_rows=RF_ROWS,
  sum_h="Result",
  sum_rows=[("Overall result", "GO", "NO-GO – see notes")],
  sum_sign="Date / signature",
  pr_h="Measurement record",
  pr_intro="For your own antennas: calibrate, measure, press SAVE and note it here. "
           "The number from Saved Results helps to find the measurement on the PC later.",
  pr_head=["Date", "Antenna / part", "Band", "No.", "Best SWR @ MHz", "2:1 width", "Notes"],
  src_h="Sources and thanks",
  src=["DipStick: github.com/HamRadioDude/NanoVNA-DipStick (HamRadioDude) · EasyVNA-TNG: github.com/AlpineRadioWaves/EasyVNA (OE4JHW)",
       "EasyVNA-TNG-F: github.com/dm5cq/NanoVNA-N_2_EaesyVVA-TNG · stock firmware: github.com/flyoob/NanoVNA-F (BH5HNU / Deepelec)",
       "This firmware is a fork for the author's own hardware. Use at your own risk, not for commercial use."],
)
