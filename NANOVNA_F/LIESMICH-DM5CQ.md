# DipStick für den originalen NanoVNA-F – Fork von DM5CQ

Stefan J. Kaiser DM5CQ / OE8KKS · Branch `nanovna-f-dm5cq` · Build `V0.2-DM5CQ-1`

Das ist DipStick von HamRadioDude (Ordner `NANOVNA_F`) mit den Funktionen, die wir für
EasyVNA-TNG-F auf einem NanoVNA-F **HW 2.2** (Deepelec) entwickelt und am Gerät geprüft haben.
Die Oberfläche ist die von DipStick.

## Was dazugekommen ist

- **USB mit Interrupt:** Das Gerät meldet sich am PC als COM-Port (ohne "Code 10").
  Befehle vom PC zeigen "PC CONNECTED" auf dem Bildschirm.
- **Helligkeit** 25 / 50 / 75 / 100 % unter SETTINGS → Brightness.
- **Dimmen** nach 1, 2, 5 oder 10 Minuten oder nie (SETTINGS → Dim after, Standard 5 min).
  Der erste Tastendruck oder die erste Berührung weckt nur den Bildschirm.
- **Lade-Anzeige:** Beim Laden steht oben rechts z. B. `83%+` in Grün.
- **23 cm:** eigene Verstärkungsstufe über 1080 MHz.
- **SWR bis 2,0 in Grün** (vorher bis 1,5).

## Aufspielen

1. Datei in `update.bin` umbenennen.
2. Mittlere Taste halten und einschalten, die Datei auf das Laufwerk kopieren.
3. Aus- und wieder einschalten.

Zurück zur Original-Firmware: genauso mit der `update.bin` von Deepelec.

## Kurzer Test nach dem Aufspielen

Der Code für USB, Helligkeit, Dimmen und Laden ist aus EasyVNA-TNG-F übernommen und dort geprüft.
Er läuft hier aber in einer anderen Firmware, deshalb einmal kurz schauen:

1. Startet das Gerät und zeigt DipStick?
2. SETTINGS → Brightness: wird es heller und dunkler?
3. Dim after auf 1 min: wird es nach einer Minute dunkel, weckt eine Taste es auf?
4. USB-Kabel am PC: erscheint ein COM-Port ohne Warnzeichen?
5. 50-Ohm-Last nach Kalibrierung: SWR nahe 1,0 und grün?

## Quellen und Dank

- DipStick: https://github.com/HamRadioDude/NanoVNA-DipStick (HamRadioDude)
- EasyVNA-TNG: https://github.com/AlpineRadioWaves/EasyVNA (OE4JHW)
- EasyVNA-TNG-F: https://github.com/dm5cq/NanoVNA-N_2_EaesyVVA-TNG (DM5CQ)
- Original-Firmware NanoVNA-F: https://github.com/flyoob/NanoVNA-F (BH5HNU / Deepelec)
