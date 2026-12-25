# Text for the V1.0-DM5CQ Quickguide and the function list (DE and EN). Short sentences on purpose.
FW = "V1.0-DM5CQ"
BIN = "NanoVNA-F_DipStick-V1.0-DM5CQ.bin"

QG_DE = dict(
  title="Quickguide · So misst du richtig",
  subtitle=f"DipStick DM5CQ für den originalen NanoVNA-F (HW 2.2) · Firmware {FW}",
  head=f"NanoVNA-F · DipStick DM5CQ · {FW} · Quickguide",
  foot="Stefan J. Kaiser DM5CQ / OE8KKS · github.com/dm5cq/NanoVNA-DipStick · Branch nanovna-f-dm5cq",
  page="Seite", subject="Quickguide zum Messen",
  sections=[
    ("1 · Die drei Grundregeln", [
      ("list", [
        "<b>Erst kalibrieren, dann messen.</b> Jeden Bereich, den du nutzt. Ohne Kalibrierung stimmt kein Wert.",
        "<b>Mit dem Zubehör kalibrieren, mit dem du misst.</b> Jeder Adapter und jedes Messkabel gehört in die Kalibrierung.",
        "<b>Die Antenne mit ihrem Antennenkabel messen.</b> Dort, wo sonst das Funkgerät angeschlossen ist. So siehst du, was dein Funkgerät sieht.",
      ]),
    ]),
    ("2 · Zubehör prüfen (RF CHECK)", [
      ("p", "Eine Last oder ein Kabel mit Wackelkontakt verdirbt jede Kalibrierung. Prüfe darum zuerst: "
            "<b>Settings › RF check</b>. Das zeigt die Rohwerte, ganz ohne Kalibrierung."),
      ("table", [["Was steckt an PORT 1", "PORT-Werte", "P2-Werte"],
                 ["nichts (offen)", "groß, über 1000", "−40 dB oder weniger"],
                 ["50-Ω-Last", "klein, unter etwa 500", "−40 dB oder weniger"],
                 ["THRU-Kabel zu PORT 2", "klein", "alle sechs etwa −4 bis −8 dB"]]),
      ("note", "Last oder Kabel leicht bewegen und mehrmals REDO drücken. Springen die Werte, ist das Teil kaputt. "
               "Aus unseren Tests: Eine Last mit losem Mittelstift sah bei 1 MHz genau aus wie ein offener Port.",
               "Wackeltest"),
    ]),
    ("3 · Kalibrieren", [
      ("p", "<b>MENU › Calibrate</b>, dann einen Bereich wählen. Ein Bereich macht alle Bänder darin bereit:"),
      ("table", [["Bereich", "Frequenz", "Bänder (Beispiele)"],
                 ["HF ALL", "1,5–31 MHz", "160 m bis 10 m, CB"],
                 ["VHF/UHF", "45–475 MHz", "6 m, 4 m, 2 m, 70 cm, Freenet, PMR446, LPD 433, Marine, Airband"],
                 ["LoRa/33cm", "800–1000 MHz", "LoRa 868 / 915, 33 cm, ADS-B 978"],
                 ["1-1.3 GHz", "1000–1300 MHz", "23 cm, ADS-B 1090 (nur PORT 1)"]]),
      ("steps", [
        "<b>START</b> drücken.",
        "<b>OPEN</b>: nichts oder den OPEN-Stecker an PORT 1, MEASURE.",
        "<b>SHORT</b>: SHORT-Stecker, MEASURE.",
        "<b>LOAD</b>: 50-Ω-Last <b>fest anschrauben</b>, MEASURE. Gerät und Last dabei nicht berühren.",
        "<b>THRU</b> (nur für PORT 2): Kabel von PORT 1 zu PORT 2, MEASURE. Oder SKIP, wenn du PORT 2 nicht brauchst. Ab 1 GHz gibt es keinen THRU.",
      ]),
      ("note", "Sieht ein Schritt falsch aus, misst das Gerät ihn von selbst noch einmal. Kommt trotzdem eine Warnung, "
               "steckt das falsche Teil oder es hat keinen Kontakt. "
               "<b>RE-CAL</b> in der Statuszeile heißt: Das Gerät ist 10 °C wärmer oder kälter als beim Kalibrieren. Dann neu kalibrieren. "
               "<b>This band only</b> ist am genauesten für ein einzelnes Band. Kalibrierst du später den ganzen Bereich, "
               "wird die Band-Kalibrierung darin gelöscht. "
               "<b>Nach jedem Firmware-Update alle Bereiche neu kalibrieren.</b>", "Gut zu wissen"),
    ]),
    ("4 · Eine Antenne messen", [
      ("steps", [
        "Das Antennenkabel dort an PORT 1, wo sonst das Funkgerät steckt. Kein Adapter, der nicht kalibriert ist.",
        "<b>Antenna Check</b>, mit <b>BAND</b> das Band wählen. Die Zielfrequenz mit den Pfeilen einstellen.",
        "<b>SWR AT TARGET</b> ablesen. Grün bis 1,50 ist sehr gut, blau bis 2,50 brauchbar, orange und rot zu hoch.",
        "<b>SHORTEN</b> oder <b>LENGTHEN</b> sagt, ob die Antenne zu lang oder zu kurz ist, mit der Länge in cm. "
        "Dafür in Settings › Antenna trim die Antennenart einstellen.",
        "Lieber etwas weniger kürzen, dann neu messen. Oder im <b>Tune Mode</b> abstimmen: Der Ton sagt dir, ob es besser wird.",
        "Gefällt dir die Messung: <b>SAVE</b>, einen Namen eingeben (z. B. DIPOL-GARTEN) und später am PC ansehen.",
      ]),
      ("note", "Die Antenne in ihrer echten Position messen. Hände, Körper und Metall in der Nähe ändern das Ergebnis. "
               "Ein langes Kabel mit viel Dämpfung lässt das SWR besser aussehen, als es an der Antenne ist. "
               "<b>Cable Check</b> zeigt dir die Dämpfung deines Kabels.", "Tipps"),
    ]),
    ("5 · PORT 2: Dämpfung, Filter, Mantelwellensperre", [
      ("p", "<b>MENU › Advanced › Loss / Gain</b> misst, wie viel ein Kabel, Dämpfungsglied oder Filter schluckt. "
            "<b>Filter Check</b> zeigt Durchlass und Sperre, <b>Choke Check</b> prüft eine Mantelwellensperre. "
            "Dafür braucht der Bereich den <b>THRU-Schritt</b>. Mit dem THRU-Kabel allein muss Loss / Gain etwa <b>0 dB</b> zeigen."),
      ("note", "PORT 2 misst an diesem Gerät nur <b>bis 1 GHz</b>. Auf 23 cm und ADS-B 1090 zeigen Loss / Gain und Filter Check "
               "„Not above 1 GHz“. SWR, Smith und R+jX an PORT 1 gehen dort normal. "
               "Zeigt Loss / Gain einen „Gewinn“ bei einem Kabel, war das THRU-Kabel schlecht: mit einem guten Kabel neu kalibrieren.",
               "Grenze"),
    ]),
    ("6 · Wenn etwas komisch aussieht", [
      ("table", [["Was du siehst", "Wahrscheinliche Ursache", "Was du tust"],
                 ["SWR mit 50-Ω-Last springt zwischen 1,0 und HI", "Last oder Buchse ohne Kontakt", "RF CHECK mit Last, Wackeltest, andere Last"],
                 ["50-Ω-Last zeigt dauerhaft nicht 1,0", "Kalibrierung mit schlechter Last", "Last prüfen, Bereich neu kalibrieren"],
                 ["THRU: „PORT 2 hears nothing“", "THRU-Kabel ohne Kontakt", "RF CHECK mit Kabel, anderes Kabel"],
                 ["Loss / Gain zeigt Gewinn", "alter THRU mit schlechtem Kabel", "Bereich mit gutem Kabel neu kalibrieren"],
                 ["RE-CAL in der Statuszeile", "Temperatur hat sich geändert", "Bereich neu kalibrieren"]]),
    ]),
  ],
)

QG_EN = dict(
  title="Quickguide · How to measure well",
  subtitle=f"DipStick DM5CQ for the original NanoVNA-F (HW 2.2) · Firmware {FW}",
  head=f"NanoVNA-F · DipStick DM5CQ · {FW} · Quickguide",
  foot="Stefan J. Kaiser DM5CQ / OE8KKS · github.com/dm5cq/NanoVNA-DipStick · branch nanovna-f-dm5cq",
  page="Page", subject="Quickguide for measuring",
  sections=[
    ("1 · The three basic rules", [
      ("list", [
        "<b>Calibrate first, then measure.</b> Every range you use. Without a calibration no reading is right.",
        "<b>Calibrate with the parts you measure with.</b> Every adapter and every test cable belongs in the calibration.",
        "<b>Measure the antenna with its feed line.</b> Where your radio is normally connected. Then you see what your radio sees.",
      ]),
    ]),
    ("2 · Check your parts (RF CHECK)", [
      ("p", "A load or cable with a bad contact spoils every calibration. So check first: "
            "<b>Settings › RF check</b>. It shows the raw readings, with no calibration at all."),
      ("table", [["On PORT 1", "PORT readings", "P2 readings"],
                 ["nothing (open)", "large, over 1000", "−40 dB or less"],
                 ["50 Ω load", "small, under about 500", "−40 dB or less"],
                 ["THRU cable to PORT 2", "small", "all six about −4 to −8 dB"]]),
      ("note", "Move the load or cable a little and press REDO a few times. If the readings jump, the part is faulty. "
               "From our tests: a load with a loose centre pin read exactly like an open port at 1 MHz.",
               "Wiggle test"),
    ]),
    ("3 · Calibrate", [
      ("p", "<b>MENU › Calibrate</b>, then pick a range. One range makes every band in it ready:"),
      ("table", [["Range", "Frequency", "Bands (examples)"],
                 ["HF ALL", "1.5–31 MHz", "160 m to 10 m, CB"],
                 ["VHF/UHF", "45–475 MHz", "6 m, 4 m, 2 m, 70 cm, Freenet, PMR446, LPD 433, Marine, Airband"],
                 ["LoRa/33cm", "800–1000 MHz", "LoRa 868 / 915, 33 cm, ADS-B 978"],
                 ["1-1.3 GHz", "1000–1300 MHz", "23 cm, ADS-B 1090 (PORT 1 only)"]]),
      ("steps", [
        "Press <b>START</b>.",
        "<b>OPEN</b>: nothing or the OPEN plug on PORT 1, MEASURE.",
        "<b>SHORT</b>: SHORT plug, MEASURE.",
        "<b>LOAD</b>: <b>screw the 50 Ω load on firmly</b>, MEASURE. Do not touch the unit or the load meanwhile.",
        "<b>THRU</b> (PORT 2 only): cable from PORT 1 to PORT 2, MEASURE. Or SKIP if you do not need PORT 2. From 1 GHz up there is no THRU.",
      ]),
      ("note", "If a step looks wrong, the unit reads it once more by itself. If a warning still comes, the wrong part is on "
               "or it has no contact. "
               "<b>RE-CAL</b> in the status bar means: the unit is 10 °C warmer or colder than when it was calibrated. Calibrate again. "
               "<b>This band only</b> is the most accurate for a single band. If you later calibrate the whole range, "
               "the band calibration inside it is cleared. "
               "<b>After every firmware update, calibrate all ranges again.</b>", "Good to know"),
    ]),
    ("4 · Measure an antenna", [
      ("steps", [
        "The feed line on PORT 1, where the radio is normally connected. No adapter that was not in the calibration.",
        "<b>Antenna Check</b>, pick the band with <b>BAND</b>. Set the target frequency with the arrows.",
        "Read <b>SWR AT TARGET</b>. Green up to 1.50 is very good, blue up to 2.50 is usable, orange and red are too high.",
        "<b>SHORTEN</b> or <b>LENGTHEN</b> says whether the antenna is too long or too short, with the length in cm. "
        "Set the antenna type in Settings › Antenna trim for that.",
        "Cut a little less, then measure again. Or tune in <b>Tune Mode</b>: the tone tells you whether it gets better.",
        "If you like the reading: <b>SAVE</b>, enter a name (e.g. DIPOLE-GARDEN) and look at it on the PC later.",
      ]),
      ("note", "Measure the antenna in its real position. Hands, body and metal nearby change the result. "
               "A long, lossy feed line makes the SWR look better than it is at the antenna. "
               "<b>Cable Check</b> shows your cable's loss.", "Tips"),
    ]),
    ("5 · PORT 2: loss, filters, chokes", [
      ("p", "<b>MENU › Advanced › Loss / Gain</b> measures how much a cable, attenuator or filter takes. "
            "<b>Filter Check</b> shows pass band and stop band, <b>Choke Check</b> tests a common-mode choke. "
            "The range needs the <b>THRU step</b> for this. With the THRU cable alone, Loss / Gain must show about <b>0 dB</b>."),
      ("note", "On this unit PORT 2 measures <b>up to 1 GHz</b> only. On 23 cm and ADS-B 1090, Loss / Gain and Filter Check show "
               "“Not above 1 GHz”. SWR, Smith and R+jX on PORT 1 work there as usual. "
               "If Loss / Gain shows “gain” on a cable, the THRU cable was bad: calibrate again with a good cable.",
               "Limit"),
    ]),
    ("6 · If something looks odd", [
      ("table", [["What you see", "Likely cause", "What to do"],
                 ["SWR on a 50 Ω load jumps between 1.0 and HI", "load or socket without contact", "RF CHECK with the load, wiggle test, another load"],
                 ["50 Ω load never reads 1.0", "calibrated with a bad load", "check the load, calibrate the range again"],
                 ["THRU: “PORT 2 hears nothing”", "THRU cable without contact", "RF CHECK with the cable, another cable"],
                 ["Loss / Gain shows gain", "old THRU with a bad cable", "calibrate the range again with a good cable"],
                 ["RE-CAL in the status bar", "the temperature changed", "calibrate the range again"]]),
    ]),
  ],
)

FL_DE = dict(
  title="Funktionsliste",
  subtitle=f"DipStick DM5CQ für den originalen NanoVNA-F (HW 2.2) · Firmware {FW}",
  head=f"NanoVNA-F · DipStick DM5CQ · {FW} · Funktionsliste",
  foot=QG_DE["foot"], page="Seite", subject="Alle Funktionen",
  intro="DipStick ist die Firmware von HamRadioDude. Dieser Fork von DM5CQ bringt sie auf den originalen NanoVNA-F (Deepelec, "
        "HW 2.2) und ergänzt die Funktionen unten. Alles ist auf HW 2.2 geprüft.",
  groups=[
    ("Antenne messen (PORT 1)", [
      ("Antenna Check", "SWR an der Zielfrequenz, bestes SWR, Impedanz Z, 2:1-Breite, SWR an den Bandkanten. "
                        "Zielfrequenz als Cyan-Linie, Bandplan (CW, DIGI, SSB, FM, SAT) in der Kurve. "
                        "SHORTEN / LENGTHEN mit Länge in cm oder Fuß für Dipol, Vertikal 1/4, End-Fed 1/2 oder Loop."),
      ("Multi-band Scan", "Alle HF-Bänder (160 m bis 10 m) oder VHF/UHF (6 m bis 23 cm) nacheinander, je Band das beste SWR mit Frequenz."),
      ("Tune Mode", "Laufende Messung an einer Frequenz zum Abstimmen. Ton: bei jedem besten SWR (Best) oder als Tonhöhe (Pitch). "
                    "„–“ / „+“ gedrückt halten wird schneller."),
      ("SWR Chart, Smith, R+jX", "Kurven mit Marker. Der Marker zeigt Frequenz, SWR, Z, |Z| und Phase. R und X in eigenen Farben."),
      ("Cable Check", "Kabellänge und Dämpfung. 16 Kabeltypen (RG-58, RG-213, Aircell, Ecoflex, H155, LMR …). "
                      "Meter oder Fuß. Vergleich mit dem Datenblatt bei 146 MHz."),
      ("Coax Test", "Wellenwiderstand (Z0) eines Kabels, mit bekannter Länge auch den Verkürzungsfaktor."),
    ]),
    ("PORT 2 (bis 1 GHz)", [
      ("Loss / Gain", "Dämpfung oder Verstärkung von Kabeln, Dämpfungsgliedern und Verstärkern."),
      ("Filter Check", "Durchlass und Sperre eines Filters."),
      ("Choke Check", "Sperrwirkung einer Mantelwellensperre über die Bänder."),
      ("THRU-Schritt", "Prüft das Kabel (Grenze −15 dB). Bei „no signal“ zeigt er, wie viele Punkte PORT 2 hörte und wo. "
                       "Vor jeder PORT-2-Messung weckt das Gerät PORT 2 kurz bei 2 m."),
    ]),
    ("Kalibrieren", [
      ("Bereiche", "HF ALL, VHF/UHF, LoRa/33cm und 1-1.3 GHz (ohne THRU). Dazu „This band only“ für ein einzelnes Band."),
      ("Sicherheit", "Jeder Punkt wird doppelt gemessen. Ein Schritt, der falsch aussieht, wird automatisch wiederholt. "
                     "Eine Messung ohne Daten wird wiederholt statt als 0 gespeichert."),
      ("Ordnung", "Ein ganzer Bereich löscht ältere Band-Kalibrierungen darin, damit immer die neueste gilt."),
      ("RE-CAL", "Warnt, wenn das Gerät 10 °C wärmer oder kälter ist als beim Kalibrieren. Die Temperatur wird je Kalibrierung gespeichert."),
    ]),
    ("Speichern und PC", [
      ("SAVE", "Speichert nur eine vollständige, frische Messung. Mit Namen (bis 12 Zeichen). 50 Messungen im Gerät."),
      ("Saved Results", "Liste in den SWR-Farben, Messungen vergleichen und löschen."),
      ("PC-Seite", "messungen.html / measurements.html in Chrome oder Edge über USB: Bilder (PNG), Tabellen (CSV), .s1p, "
                   "Vergleich, Bericht als PDF, Live-Ansicht und Bildschirmfoto."),
      ("Startbild", "Eigenes Bild beim Einschalten (z. B. das OV-Logo), über bootbild.html / bootimage.html. Bleibt bei Updates erhalten."),
      ("NanoVNA-Saver", "Meldet sich als NanoVNA-F mit 1,3 GHz. S11 überall, S21 bis 1 GHz."),
    ]),
    ("Anzeige und Bedienung", [
      ("Lesbarkeit", "Große, fette Schrift, dicke Kurven, Hilfetexte in Seiten (MORE)."),
      ("SWR-Farben", "Grün bis 1,50 (GOOD), blau bis 2,50 (OK), orange bis 2,99 (HIGH), rot ab 3,0 (BAD). Im Thema DAY dunkle Farben."),
      ("Themen", "DT, NIGHT, DAY, PHOSPHOR, CB SAFE, CONTRAST, AMBER. Marker in einer gut sichtbaren Farbe je Thema."),
      ("Bildschirm", "Helligkeit 25–100 %, Dimmen nach 1, 2, 5, 10 Minuten oder nie."),
      ("Akku", "Ladestand mit „+“ beim Laden, Warnung mit Ton unter 15 %."),
      ("Rufzeichen", "Groß beim Start und im Hauptmenü, Eingabe über die Bildschirm-Tastatur."),
      ("Bänder", "Amateurfunk 160 m bis 23 cm mit 4 m, dazu Freenet, PMR446, LPD 433, CB, Marine, Airband, ADS-B und LoRa. ITU-Region wählbar."),
    ]),
    ("Prüfen und Technik", [
      ("RF CHECK", "Rohwerte von Referenz und Port bei 1, 10, 145, 435, 900 und 1296 MHz, PORT 2 mit Pegel in dB, "
                   "Zwischenfrequenz, Prozessor-Temperatur, Akku und USB-Zustand."),
      ("USB", "Stabile Verbindung mit Interrupt, kein „Code 10“. Erkennt, ob ein PC dran ist."),
      ("Konsole", "Befehle wie scan, capture (Bildschirmfoto) und logo (Startbild)."),
    ]),
  ],
  limits_h="Bekannte Grenzen dieser Hardware",
  limits=["PORT 2 (S21) misst nur bis 1 GHz. Darüber nur PORT 1.",
          "Über 300 MHz arbeitet das Gerät mit Oberwellen. Die Werte rauschen dort mehr. Dann zweimal messen."],
)

FL_EN = dict(
  title="Function list",
  subtitle=f"DipStick DM5CQ for the original NanoVNA-F (HW 2.2) · Firmware {FW}",
  head=f"NanoVNA-F · DipStick DM5CQ · {FW} · Function list",
  foot=QG_EN["foot"], page="Page", subject="All functions",
  intro="DipStick is HamRadioDude's firmware. This fork by DM5CQ brings it to the original NanoVNA-F (Deepelec, HW 2.2) "
        "and adds the functions below. Everything was checked on HW 2.2.",
  groups=[
    ("Measuring antennas (PORT 1)", [
      ("Antenna Check", "SWR at the target frequency, best SWR, impedance Z, 2:1 width, SWR at the band edges. "
                        "Target as a cyan line, band plan (CW, DIGI, SSB, FM, SAT) in the curve. "
                        "SHORTEN / LENGTHEN with a length in cm or feet for dipole, vertical 1/4, end-fed 1/2 or loop."),
      ("Multi-band Scan", "All HF bands (160 m to 10 m) or VHF/UHF (6 m to 23 cm) in turn, the best SWR and its frequency for each band."),
      ("Tune Mode", "A running reading at one frequency for tuning. Tone: at each new best SWR (Best) or as a pitch (Pitch). "
                    "Holding “–” / “+” goes faster."),
      ("SWR Chart, Smith, R+jX", "Curves with a marker. The marker shows frequency, SWR, Z, |Z| and phase. R and X in their own colours."),
      ("Cable Check", "Cable length and loss. 16 cable types (RG-58, RG-213, Aircell, Ecoflex, H155, LMR …). "
                      "Metres or feet. Compared with the data sheet at 146 MHz."),
      ("Coax Test", "A cable's impedance (Z0) and, with its real length known, its velocity factor."),
    ]),
    ("PORT 2 (up to 1 GHz)", [
      ("Loss / Gain", "Loss or gain of cables, attenuators and amplifiers."),
      ("Filter Check", "Pass band and stop band of a filter."),
      ("Choke Check", "How well a common-mode choke blocks, across the bands."),
      ("THRU step", "Checks the cable (limit −15 dB). With “no signal” it shows how many points PORT 2 heard and where. "
                    "Before every PORT 2 reading the unit briefly wakes PORT 2 at 2 m."),
    ]),
    ("Calibrating", [
      ("Ranges", "HF ALL, VHF/UHF, LoRa/33cm and 1-1.3 GHz (no THRU). Plus “This band only” for a single band."),
      ("Safety", "Every point is read twice. A step that looks wrong is read again by itself. "
                 "A reading without data is taken again instead of stored as 0."),
      ("Order", "A whole range clears older band calibrations inside it, so the newest one always counts."),
      ("RE-CAL", "Warns when the unit is 10 °C warmer or colder than when calibrated. The temperature is kept with each calibration."),
    ]),
    ("Saving and PC", [
      ("SAVE", "Saves only a complete, fresh sweep. With a name (up to 12 characters). 50 measurements in the unit."),
      ("Saved Results", "A list in the SWR colours, compare and delete measurements."),
      ("PC page", "messungen.html / measurements.html in Chrome or Edge over USB: pictures (PNG), tables (CSV), .s1p, "
                  "compare, report as PDF, live view and screenshot."),
      ("Start picture", "Your own picture at switch-on (e.g. your club logo), via bootbild.html / bootimage.html. Kept through updates."),
      ("NanoVNA-Saver", "Shows up as NanoVNA-F with 1.3 GHz. S11 everywhere, S21 up to 1 GHz."),
    ]),
    ("Display and controls", [
      ("Readability", "Large, bold type, thick curves, help texts in pages (MORE)."),
      ("SWR colours", "Green up to 1.50 (GOOD), blue up to 2.50 (OK), orange up to 2.99 (HIGH), red from 3.0 (BAD). Dark colours in the DAY theme."),
      ("Themes", "DT, NIGHT, DAY, PHOSPHOR, CB SAFE, CONTRAST, AMBER. The marker in a well visible colour for each theme."),
      ("Screen", "Brightness 25–100 %, dimming after 1, 2, 5, 10 minutes or never."),
      ("Battery", "Charge level with “+” while charging, warning with a tone under 15 %."),
      ("Call sign", "Shown big at start and on the main menu, entered with the on-screen keyboard."),
      ("Bands", "Amateur bands 160 m to 23 cm including 4 m, plus Freenet, PMR446, LPD 433, CB, Marine, Airband, ADS-B and LoRa. ITU region selectable."),
    ]),
    ("Checks and internals", [
      ("RF CHECK", "Raw reference and port levels at 1, 10, 145, 435, 900 and 1296 MHz, PORT 2 with its level in dB, "
                   "intermediate frequency, processor temperature, battery and USB state."),
      ("USB", "A stable link driven by interrupt, no “Code 10”. Knows whether a PC is connected."),
      ("Console", "Commands such as scan, capture (screenshot) and logo (start picture)."),
    ]),
  ],
  limits_h="Known limits of this hardware",
  limits=["PORT 2 (S21) measures up to 1 GHz only. Above that, PORT 1 only.",
          "Above 300 MHz the unit works on harmonics. Readings are noisier there. Measure twice there."],
)
