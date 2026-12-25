# DipStick für den originalen NanoVNA-F – Fork von DM5CQ

Stefan J. Kaiser DM5CQ / OE8KKS · Branch `nanovna-f-dm5cq` · Build `V1.0-DM5CQ`

Das ist DipStick von HamRadioDude (Ordner `NANOVNA_F`) mit den Funktionen, die wir für
EasyVNA-TNG-F auf einem NanoVNA-F **HW 2.2** (Deepelec) entwickelt und am Gerät geprüft haben.
Die Oberfläche ist die von DipStick.

## Was drin ist

**Aus Version 1 (am Gerät geprüft):**
- USB mit Interrupt: COM-Port am PC ohne „Code 10“.
- Helligkeit 25 / 50 / 75 / 100 % und Dimmen nach 1, 2, 5, 10 Minuten oder nie.
- Lade-Anzeige: oben rechts z. B. `83%+` in Grün.
- 23 cm: eigene Verstärkungsstufe über 1080 MHz.

**Neu in Version 2:**
- **Bessere Lesbarkeit:** kleine Schrift fett und größer, hellere Beschriftungen, Kurven doppelt so dick.
  Lange Hilfetexte kommen in Seiten (MORE blättert).
- **SWR-Farben:** bis 1,50 grün (GOOD), bis 2,50 blau (OK, im Thema AMBER gelb), bis 2,99 orange (HIGH), ab 3,0 rot (BAD).
  Die SWR-Kurve wechselt die Farbe mit dem Wert.
- **Themen CONTRAST und AMBER** (Settings → Theme).
- **PORT 2 / THRU (S21):** Kalibrieren mit THRU-Schritt, dann gehen die DipStick-Seiten
  Loss / Gain, Filter Check und Choke Check (Mantelwellensperre). Messung über den Codec-Eingang IN1,
  wie in EasyVNA-TNG-F (dort THRU 0 dB am Gerät geprüft).
- **Rufzeichen:** Settings → Call sign. Eingabe über eine Tastatur auf dem Touchscreen (A–Z, 0–9, / und -,
  bis 10 Zeichen). Es steht groß beim Start und im Hauptmenü.
- **Messungen speichern:** In Antenna Check mit **SAVE**. Das Gerät hebt die letzten 20 Sweeps auf.
  Am PC holt die Seite `tools/dm5cq/messungen.html` (englisch: `measurements.html`) sie über USB ab und macht daraus **PNG-Bilder**,
  **CSV-Tabellen** und **.s1p-Dateien**.
- **Ton beim besten SWR:** In Tune Mode piept es bei jedem neuen besten SWR (unter 3).
  Abschalten: Settings → Tune beep.
- **Schneller verstellen:** In Tune Mode „–“ oder „+“ auf dem Bildschirm gedrückt halten.
  Nach 2 und 4 Sekunden wird es schneller (wie bei den Tasten).
- **RF CHECK:** Settings → RF check. Pegel von Referenz und Port bei 1 MHz bis 1296 MHz,
  ZF, Prozessor-Temperatur, Akku und USB.
- **NanoVNA-Saver:** Das Gerät meldet sich jetzt als „NanoVNA-F“ (nicht mehr „F_V2“), mit 1,3 GHz
  und gemessenem PORT 2.

**Version 3 (Korrektur):**
- **USB:** Der Pin PC10, der dem PC „Gerät angesteckt“ meldet, wurde nie als Ausgang geschaltet.
  Das hat nur geklappt, wenn der Bootloader ihn so hinterlassen hatte. Jetzt schaltet die Firmware
  ihn selbst, wie EasyVNA-TNG-F.
- **AMBER:** SWR 1,51 bis 2,50 in warmem Gelb statt Blau.
- **Am Gerät geprüft (HW 2.2, DM5CQ):** USB wird wieder erkannt, die gespeicherten Messungen kommen
  über die PC-Seite als Bilder an.

**Version 4 (Korrektur):**
- **USB- und Lade-Anzeige:** Nach dem Abziehen des Kabels blieb „CONNECTED“ und „CHARGING“ stehen,
  weil das Gerät nicht merkt, dass das Kabel weg ist. Jetzt zählt es die Pakete, die der PC jede
  Millisekunde schickt: kommen 0,3 s keine, ist kein PC mehr dran. Die Lade-Anzeige erkennt das
  Abziehen des Ladegeräts jetzt schon bei 25 mV Spannungsabfall (vorher 60 mV).
  RF CHECK zeigt bei USB „no cable / no PC“, „cable in, port not set up“ oder „CONNECTED“.

**Version 4:** Am Gerät geprüft (HW 2.2, DM5CQ): **alle Tests GO** – USB, Lade-Anzeige,
PORT 2 / THRU, RF CHECK, Ton, Halten in Tune Mode, Rufzeichen, Messungen speichern und am PC abrufen.

**Version 5: eigenes Startbild**
- Ein eigenes Bild (z. B. das Logo des Ortsverbands) erscheint beim Einschalten über dem Rufzeichen.
- Austauschen am PC mit `tools/dm5cq/bootbild.html` (englisch: `bootimage.html`, Chrome oder Edge):
  Bild wählen, Breite einstellen, „Ins Gerät laden“. Löschen geht dort auch.
- Das Bild wird auf 16 Farben gebracht und darf bis 480 × 520 Punkte und 64 KB groß sein.
  Es liegt im Flash ab 0x0804C800, getrennt von Programm, Kalibrierungen und Einstellungen.
  Ein Firmware-Update löscht es nicht.
- Übertragung mit dem neuen Konsolenbefehl `logo` (begin / w / end / clear). Der Kopf mit der
  Prüfsumme wird zuletzt geschrieben: ein abgebrochenes Bild wird nie angezeigt.
- Geprüft im Emulator mit der echten Firmware: das OV-C15-Logo kommt Punkt für Punkt so heraus
  wie in der Vorschau der Seite.

**Version 5:** Am Gerät geprüft (HW 2.2, DM5CQ): alles GO, auch das Startbild.

**Version 6: Bänder, Kabel, Lesbarkeit**
- **Multiband-Scan HF und VHF/UHF:** Die Taste unten links schaltet zwischen HF (160 m bis 10 m) und
  VHF/UHF (6 m, 4 m, 2 m, 70 cm, 23 cm). Jede Zeile zeigt das beste SWR mit Frequenz und einen Balken in der SWR-Farbe.
- **Antenna Check:** TARGET und MODE groß und fett, die Frequenz im Rahmen.
- **Smith-Diagramm:** Außenkreis und 2:1-Kreis dicker, Gitterlinien heller.
- **Marker:** eigene, gut sichtbare Farbe je Farbschema (DT Magenta, NIGHT Hellrot, DAY dunkles Magenta,
  PHOSPHOR und CONTRAST Cyan, CB SAFE und AMBER Weiß). In der SWR-Kurve eine dicke Linie mit Dreieck,
  im Smith-Diagramm ein großes Quadrat, in Antenna Check die Linie am Dip.
- **Kabel-Check:** 16 Kabeltypen in zwei Spalten, die in DL und OE üblichen zuerst: RG-58, RG-213, Aircell 5 (VF 0,82),
  Aircell 7 (0,85), Ecoflex 10 (0,86), Ecoflex 10 Plus (0,85), Ecoflex 15 (0,85), H155 (0,80), Hyperflex 10 (0,87),
  Aircom Premium (0,85), dazu RG-8X, LMR-400, LMR-240, RG-174, RG-316, RG-59 (75 Ω). RG-6 ist dafür weggefallen.
- **Neue Bänder und Dienste:** 4 m (70,0–70,5 MHz, IARU-Region-1-Plan; in DL nur zeitweise 70,150–70,210 MHz
  geduldet, in OE nicht freigegeben – also nur zum Messen), Freenet (149,01875–149,11875 MHz), PMR446 (446,0–446,2 MHz),
  LPD 433 (433,050–434,790 MHz). In Region 1 stehen unter BAND → Other services Freenet, PMR446, LPD 433, CB, Marine,
  Airband und ADS-B; MURS und GMRS/FRS (USA) nur noch in Region 2.
- **Thema DAY (hell):** SWR-Farben dunkel (Dunkelgrün, Dunkelblau, Dunkelorange, Dunkelrot), auch die 2:1-Linie, damit sie auf Weiß gut lesbar sind.

**Version 7: Abstimmen, Speichern, PC**
- **Kabel-Check in Meter** (Standard; „FT“ schaltet auf Fuß). Neue Zeile **DATASHEET 146 MHz**: die Dämpfung laut
  Hersteller-Datenblatt für die gemessene Länge, zum Vergleich mit der gemessenen (SSB-Electronic, Times Microwave;
  für Hyperflex 10, RG-8X und RG-59 fehlen verlässliche Daten, dort steht nichts). „Aircom Plus“ heißt jetzt „Aircom Premium“.
- **Antenna Check:** die Zielfrequenz (der bewegliche Marker) als dicke **Cyan-Linie** mit Dreieck (im Thema DAY dunkles Türkis,
  bei NIGHT rot, bei PHOSPHOR weiß, bei CONTRAST gelb). Oben in der Kurve der **Bandplan** der IARU-Region 1 (CW, DIGI, SSB, FM, SAT).
  Neben SHORTEN/LENGTHEN steht die Änderung in **cm** für einen Halbwellen-Dipol (Vertikal λ/4: die Hälfte).
- **Saved Results** in den SWR-Farben (grün bis 1,5, blau, orange, rot) in allen Themen.
- **Messung mit Namen:** nach SAVE erscheint die Tastatur, bis 12 Zeichen (z. B. DIPOL-GARTEN), oder **SKIP**.
  Der Name steht in Saved Results und auf der PC-Seite.
- **50 Messungen** im Speicher statt 20 (neu ab 0x0805C800). Die alten 20 bleiben lesbar: die PC-Seite holt beide.
- **Tune beep:** Settings › Tune beep schaltet **Best** (Piep bei jedem neuen besten SWR) › **Pitch** (Ton nach jeder Messung,
  2500 Hz bei SWR 1 bis 300 Hz bei 3) › **Off**.
- **Akku unter 15 %:** Anzeige weiß auf rot und ein Ton (wieder erst nach über 18 % oder beim Laden).
- **RE-CAL:** steht statt „CAL OK“, wenn der Prozessor 10 °C wärmer oder kälter ist als beim Kalibrieren (bzw. beim Einschalten).
- **Bildschirmfoto:** neuer Konsolenbefehl `capture` (Bild lauflängen-codiert in Hex).
- **PC-Seite neu** (`tools/dm5cq/messungen.html` / `measurements.html`, erzeugt mit `make_pages.py`): feines Gitter, SWR-Zonen,
  2:1-Punkte und 2:1-Breite im Bild; Messungen **vergleichen**, **Bericht drucken / als PDF**, **Live-Ansicht** und **Bildschirmfoto**.

**Version 7:** Am Gerät geprüft (HW 2.2, DM5CQ): alle Tests und Messungen GO.

**Version 8 (Korrektur):**
- **THRU bei 23 cm:** Über 1 GHz hört PORT 2 (Codec-Eingang IN1) viel weniger als die Messbrücke, weil das Signal
  aus Oberwellen kommt. Der THRU-Schritt meldete deshalb „no signal“, obwohl das Kabel steckte. Über 1 GHz gilt jetzt
  −50 dB statt −30 dB als Grenze.
- **RF CHECK:** drei neue Zeilen **P2 435 / 900 / 1296 MHz** zeigen den Pegel an PORT 2. Mit Kabel PORT 1 › PORT 2 sollen
  sie deutlich höher sein als ohne. So sieht man, ob bei 23 cm genug ankommt.
- **PC-Seite:** oben steht jetzt die Version der Seite (z. B. „· V0.2-DM5CQ-8“). Fehlen im Bild die farbigen Bereiche,
  die feinen Linien und der Marker, ist noch eine alte Seite offen.

**Version 9: aus dem Vergleich mit dem Original (HamRadioDude, Stand 23.12.2026)**
- **SAVE nur mit vollständiger Messung:** SAVE macht erst eine neue, ganze Messung und speichert nur, wenn sie
  vollständig ist (sonst „NOT SAVED: SWEEP“). Vorher konnte eine halbe Kurve gespeichert werden (aus dem DeepVNA-Zweig).
- **Antenna trim** (Settings): Dipol / V, Vertikal λ/4, End-Fed λ/2, Loop oder Off. Antenna Check zeigt unter dem Abstand
  die Länge zum Kürzen/Verlängern, z. B. „~4.5 cm each end“; in Meter oder Fuß wie der Kabel-Check. Ersetzt „dipole ~… cm“.
- **THRU:** neben „no signal“ steht jetzt, wie viele dB PORT 2 unter der Messbrücke liegt (Mittel über die Messung).
  Die −50-dB-Grenze aus Version 8 ist wieder weg (sie hätte Rauschen als THRU angenommen).
- **PORT 2 geht bis 1,3 GHz** (RF CHECK mit Version 9, HW 2.2, 24.12.2026), P2 bei 1 / 10 / 145 / 435 / 900 / 1296 MHz:
  mit THRU-Kabel 23540 / 23192 / 17945 / 15380 / 12870 / 17928, ohne Kabel 0 / 0 / 6 / 12 / 108 / 159.
  Die früheren kleinen Werte (Version 8) kamen also nicht vom Gerät, sondern vermutlich von einer schlechten Kabel-Verbindung.
- **RF CHECK:** P2-Zeilen jetzt für alle sechs Frequenzen (1, 10, 145, 435, 900, 1296 MHz).
- **Marker** in SWR Chart, Smith und R + jX zeigt auch **|Z| und Phase** (upstream #70).

**Version 10 (Messhilfe für 23 cm):** Mit THRU-Kabel ist PORT 2 bei 1296 MHz laut Rohwert (pp) kräftig, der THRU-Schritt
für 1–1,3 GHz meldet aber „no signal −51 dB“. RF CHECK zeigt deshalb in den P2-Zeilen jetzt zusätzlich **S21 in dB** –
den Teil bei der 5-kHz-Zwischenfrequenz, mit dem auch die Messung rechnet (gleicher Aufruf wie im Sweep).
Mit Kabel sollte dort etwa 0 bis −10 dB stehen. Steht bei 1296 MHz viel weniger, kommt das Signal an PORT 2 nicht auf der
richtigen Frequenz an (Oberwellen-Betrieb), und der Fehler liegt im Empfangsweg, nicht im Kabel.

**Version 11 (Korrektur THRU 23 cm):** RF CHECK mit Version 10 (HW 2.2): S21 mit THRU-Kabel −6,3 / −6,3 / −6,3 / −7,5 /
−8,0 / −5,4 dB bei 1 / 10 / 145 / 435 / 900 / 1296 MHz, ohne Kabel −99 / −99 / −78 / −71 / −50 / −46 dB. PORT 2 geht also
bis 1,3 GHz. Der THRU-Schritt verglich PORT 2 aber mit dem Reflexions-Term der Kalibrierung (Regel vom F V2) und lehnte
1–1,3 GHz mit „−50 dB“ ab. Jetzt wird PORT 2 für sich bewertet: ein Punkt gilt als zu schwach unter −25 dB, und neben
„no signal“ steht der gemessene PORT-2-Pegel selbst.

**Version 1.0 – Release Candidate 1 (`V1.0-DM5CQ-RC1`)**
Alles aus V0.2-DM5CQ-1 bis -11, dazu:
- **RE-CAL** bezieht sich jetzt auf die Temperatur beim Kalibrieren. Sie wird je Kalibrier-Platz dauerhaft gespeichert
  (beim Rufzeichen), gilt also auch nach Aus- und Einschalten. Für Kalibrierungen von vor dieser Version gilt weiter die
  Temperatur beim Einschalten.
- **R + jX Chart:** Gitter wie beim Smith-Diagramm gut sichtbar (Viertel-Linien, zehn senkrechte Linien, Null-Linie 2 px).
  X hat bei CONTRAST eine eigene Farbe (gelb statt weiß wie R), bei PHOSPHOR weiß statt grün; X-Linie 3 px.

**RC2 bis RC6 (Tests auf HW 2.2, 25.12.2026)**
- **PORT 2 misst nur bis 1 GHz.** Mit gutem THRU-Kabel hörte der THRU-Schritt bei 1–1,3 GHz keinen einzigen von
  201 Punkten („PORT 2 hears 0 of 201“), auch nicht mit der Messweise von RF CHECK. SWR an PORT 1 ist dort aber
  verlässlich (50-Ω-Last: 1,00 bei 49,9 Ω). Deshalb ab RC6:
  - Kalibrieren von **1–1,3 GHz** endet nach OPEN, SHORT, LOAD. **Kein THRU-Schritt.**
  - **Loss / Gain** und **Filter Check** zeigen für Bänder ab 1 GHz (23 cm, ADS-B 1090) „Not above 1 GHz“, nur BACK.
  - **SWR, Smith, R+jX und Antenna Check** gehen auf 23 cm wie bisher.
  - In NanoVNA-Saver ist S21 nur bis 1 GHz verlässlich.
  - Bis 1 GHz (HF, VHF/UHF, LoRa/33 cm) bleibt PORT 2 wie gehabt: THRU angenommen, Loss / Gain 0,0 dB.
- **THRU-Grenze −15 dB** (vorher −25 dB): Ein Kabel mit Wackelkontakt fällt beim Kalibrieren auf. Vorher ließ so ein
  Kabel kapazitive Kopplung als THRU durch, danach zeigte Loss / Gain auf 6 m „+21 dB Gewinn“.
- Der **THRU-Schritt** misst PORT 2 Punkt für Punkt wie RF CHECK (10 ms je Punkt).
- Wird der THRU abgelehnt, stehen zwei **Diagnose-Zeilen** unter der Warnung: die Bereichsmitte so, wie der Schritt
  und wie RF CHECK sie misst, mit Rohpegel (pp), und wie viele Punkte PORT 2 hörte, in welchem Bereich.
- **Tipp aus den Tests:** Ein THRU-Kabel mit losem Innenleiter misst bei 1 MHz z. B. −56 dB statt −6 dB, bei
  1296 MHz aber normal. Vor dem Kalibrieren mit RF CHECK prüfen: alle sechs P2-Werte sollen etwa −4 bis −8 dB zeigen.

**RC7:** Nach dem Einschalten war PORT 2 taub (Loss / Gain auf PMR446 „at least 60 dB“ mit THRU-Kabel), bis einmal
im 2-m-Band gemessen wurde. Danach ging alles bis 900 MHz, bis zum Ausschalten (wiederholbar). Jetzt misst die Firmware
vor der ersten PORT-2-Messung nach dem Einschalten selbst kurz fünf Punkte von 143 bis 147 MHz.

**RC8:** PORT 2 schläft auch nach OPEN / SHORT / LOAD wieder ein (THRU auf LoRa/33cm: „PORT 2 hears 0 of 201“).
Deshalb kommt der kurze Weckruf bei 143–147 MHz jetzt vor **jeder** Messreihe mit PORT 2: jeder Sweep mit S21
(Loss / Gain, Filter, Choke), der THRU-Schritt und ein PC-Scan mit S21. Das kostet etwa 0,2 s je Sweep.

**RC9:** Jede Messreihe beginnt sauber, egal was vorher gemessen wurde: Vor jedem Sweep, dem THRU-Schritt, RF CHECK
und jedem PC-Scan werden Frequenz-Chip (Si5351) und Codec komplett neu eingestellt, wie nach dem Einschalten
(zusammen etwa 0,1 s).

**RC10:** Der LOAD-Schritt meldete ab und zu „kein LOAD“, obwohl die Last steckte. Jetzt wird ein Kalibrier-Schritt
(OPEN, SHORT, LOAD), der falsch aussieht, automatisch **ein zweites Mal gemessen**. Erst wenn auch die zweite Messung
falsch aussieht, kommt die Warnung. Ein wirklich falsches Teil wird so weiter erkannt, nur etwa 3 s später.

**RC11:** Liefert der Codec kurz keine Daten, wurde bisher **0** als Messwert gespeichert. Ein solcher Punkt in einer
Kalibrierung ergab an offenem PORT 1 „Z −30 − j12 Ω“ und einen falschen Dip auf 70 cm. Jetzt:
- Eine Messung ohne Daten wird wiederholt (bis zu dreimal), bei PORT 1 und PORT 2.
- Beim **Kalibrieren** wird jeder Punkt doppelt gemessen. Weichen beide um mehr als 3 % ab, entscheidet eine dritte
  Messung, und die zwei passenden zählen. Ein Kalibrier-Schritt dauert dadurch etwa doppelt so lang.
- **Nach dem Aufspielen von RC11 bitte alle Bereiche neu kalibrieren.** Ältere Kalibrierungen können einen solchen
  Null-Punkt enthalten.

**RC12:** Das komplette Zurücksetzen von Frequenz-Chip und Codec vor jedem Sweep (RC9) ist wieder **entfernt**. Damit
stimmte PORT 1 nicht mehr: frische Kalibrierung, 50-Ω-Last, auf 10 m SWR 2,32 bei 21,6 Ω, auf anderen Bändern
1,00 bis 1,05 von Sweep zu Sweep. Bis RC8 zeigte dieselbe Last auf allen Bändern 1,00 bei 50,0 Ω. Es bleiben: der
Weckruf für PORT 2 (RC8), das zweite Messen eines falsch aussehenden Kalibrier-Schritts (RC10) und das Wiederholen
einer Messung ohne Daten mit doppelt gemessenen Kalibrierpunkten (RC11). **Nach dem Aufspielen bitte neu kalibrieren.**

**RC13:** Für ein Band nimmt das Gerät die **engste** Kalibrierung, die es abdeckt. Eine ältere „This band only“-
Kalibrierung (z. B. für 10 m oder 12 m) gewann deshalb auch nach frischem HF ALL weiter: 50-Ω-Last auf 12 m 33 Ω
(SWR 1,51), auf 10 m 21,6 Ω, alle anderen Bänder 1,00. Jetzt löscht das Kalibrieren eines ganzen Bereichs (HF ALL,
VHF/UHF, LoRa/33cm) die hier gemachten engeren Kalibrierungen innerhalb dieses Bereichs. Übernommene Kalibrierungen
der Original-Firmware bleiben.

**V1.0-DM5CQ:** der Stand von RC13, nur mit neuer Versionsnummer. Dazu gibt es einen **Quickguide** (so misst du richtig)
und eine **Funktionsliste**, je deutsch und englisch. Wichtig: **Last und THRU-Kabel zuerst mit RF CHECK prüfen.**
Eine Last ohne Kontakt am Mittelstift sah im Test aus wie ein offener Port und machte jede Kalibrierung falsch
(SWR 1,40–1,53 statt 1,00). **Nach dem Aufspielen alle Bereiche neu kalibrieren.**

**Quickguide und Funktionsliste (PDF):** `dm5cq/NanoVNA-F_DipStick-DM5CQ_Quickguide_DE.pdf` / `_EN.pdf`,
`dm5cq/NanoVNA-F_DipStick-DM5CQ_Funktionsliste_DE.pdf` / `_Function-List_EN.pdf` (erzeugt mit `tools/dm5cq/guide/make_docs.py`).

**Test-Checkliste und Kurzanleitung zum Ausdrucken (PDF):** `dm5cq/NanoVNA-F_DipStick-DM5CQ_Testcheckliste_DE.pdf`,
englisch `dm5cq/NanoVNA-F_DipStick-DM5CQ_Test-Checklist_EN.pdf` (erzeugt mit `tools/dm5cq/guide/make_guide.py`).

## Aufspielen

1. Datei in `update.bin` umbenennen.
2. Mittlere Taste halten und einschalten, die Datei auf das Laufwerk kopieren.
3. Aus- und wieder einschalten.

Kalibrierungen und Einstellungen bleiben erhalten. Zurück zur Original-Firmware: genauso mit der
`update.bin` von Deepelec.

## Test am Gerät

Neu und noch nicht am Gerät geprüft sind: PORT 2 in DipStick, Rufzeichen, Messungen speichern,
Ton, Halten in Tune Mode, RF CHECK, Erkennung in NanoVNA-Saver. Bitte einmal durchgehen:

1. **Start:** Rufzeichen eingeben (Settings → Call sign → tippen → SAVE), aus- und einschalten.
   Steht es groß auf dem Startbildschirm und im Hauptmenü?
2. **SWR-Farben:** Antenne messen. Passen Farbe und Wort zum Wert?
3. **RF CHECK** mit offenem PORT 1: PORT-Werte groß (über 1000)? Mit 50-Ohm-Last: PORT klein (unter etwa 300)?
   Die Werte bitte mit den Fotos aus EasyVNA-TNG-F vergleichen.
4. **PORT 2:** Calibrate mit OPEN, SHORT, LOAD und **THRU** (kurzes Kabel PORT 1 → PORT 2).
   Danach Advanced → Loss / Gain mit dem Kabel: etwa 0 dB? Ohne Kabel: tief (−40 dB oder weniger)?
   Nur bis 1 GHz: Bei 1–1,3 GHz gibt es keinen THRU-Schritt, Loss / Gain auf 23 cm zeigt „Not above 1 GHz“.
5. **Tune Mode:** piept es, wenn das SWR besser wird? „+“ gedrückt halten: wird es schneller?
6. **Speichern:** in Antenna Check SAVE drücken. Am PC `messungen.html` in Chrome oder Edge öffnen,
   „Mit NanoVNA verbinden“, COM-Port wählen. Erscheint die Messung als Bild?
7. **NanoVNA-Saver:** verbinden, einen Sweep machen (bis 1,3 GHz). Kommen S11 und S21? (S21 nur bis 1 GHz verlässlich.)
   Optional mit Python: `python3 tools/fv2_shell_replay.py COM8` (braucht `pip install pyserial`).

## Technik

- Programm 151 KB von 160 KB (Grenze des Bootloaders, an HW 2.2 gemessen).
- Rufzeichen und Messungen liegen im Flash ab 0x08047000 (22 KB), hinter DipSticks eigenem Bereich.
  Die Einstellungen der Original-Firmware liegen bei 0x08078000 und werden nicht berührt.
- Schrift: Atkinson Hyperlegible (SIL OFL), mit `tools/dtfont.py ... 1.5 f1` erzeugt.
- Simulator: alle Tests laufen durch, auch die neuen für den NanoVNA-F (Rufzeichen-Tastatur,
  RF CHECK, Ton, Speichern, PORT-2-Seiten, NanoVNA-Saver-Kennung).

## Quellen und Dank

- DipStick: https://github.com/HamRadioDude/NanoVNA-DipStick (HamRadioDude)
- EasyVNA-TNG: https://github.com/AlpineRadioWaves/EasyVNA (OE4JHW)
- EasyVNA-TNG-F: https://github.com/dm5cq/NanoVNA-N_2_EaesyVVA-TNG (DM5CQ)
- Original-Firmware NanoVNA-F: https://github.com/flyoob/NanoVNA-F (BH5HNU / Deepelec)
- NanoVNA-Saver: https://github.com/NanoVNA-Saver/nanovna-saver
