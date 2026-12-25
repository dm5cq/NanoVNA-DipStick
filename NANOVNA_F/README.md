# DipStick for the original NanoVNA-F (experimental)

> **DM5CQ fork (branch `nanovna-f-dm5cq`, build `V1.0-DM5CQ`).** DipStick's screens, plus the parts
> that were worked out and checked on a NanoVNA-F **HW 2.2** (Deepelec) for
> [EasyVNA-TNG-F](https://github.com/dm5cq/NanoVNA-N_2_EaesyVVA-TNG):
>
> | Added | Where it comes from / state |
> |---|---|
> | USB console (`DT_FV2_USB`) with its interrupt (vector 20); PC10 (D+ pull-up) made an output in usb_start (V0.2-DM5CQ-3: after a normal start the bootloader leaves it an input) | checked on HW 2.2 with V0.2-DM5CQ-3 (COM port) |
> | Brightness, *Dim after*, charge mark `83%+`, 23 cm gain step | EasyVNA-TNG-F; checked on HW 2.2 |
> | PORT 2 (S21) through the codec's IN1: THRU step, Loss / Gain, Filter Check, Choke Check | receiver code from EasyVNA-TNG-F; checked on HW 2.2 up to 1 GHz (Loss / Gain 0.0 dB on 10 m to 33 cm); not offered from 1 GHz up |
> | SWR colours (green to 1.5, blue to 2.5, orange under 3, red from 3), curves 4 px coloured by SWR | new; simulator |
> | Bolder, bigger small print (Atkinson 700, `dtfont.py ... 1.5 f1`), help in pages, CONTRAST and AMBER themes | new; simulator |
> | Call sign with an on-screen keyboard (Settings), shown at start and on the main menu | new; simulator |
> | Measurement log: SAVE in Antenna Check keeps the last 20 sweeps (1 KB each at 0x08047800); `tools/dm5cq/measurements.html` (English) or `messungen.html` (German) reads them with `dump` over USB (Web Serial) and makes PNG, CSV and .s1p | checked on HW 2.2 with V0.2-DM5CQ-3 (read over USB, pictures as expected) |
> | Tune beep at each new best SWR (Settings > Tune beep), hold - / + on the screen to step faster | new; simulator |
> | RF CHECK (Settings): raw levels 1 MHz to 1296 MHz, IF, chip temperature, battery, USB | EasyVNA-TNG-F's check; simulator |
> | Start picture: up to 480 x 520 in 16 colours, run-length coded, 64 KB at 0x0804C800 (survives firmware updates); console `logo begin / w / end / clear`; `tools/dm5cq/bootimage.html` (English) or `bootbild.html` (German) converts, previews and sends it | new in V0.2-DM5CQ-5; firmware decode checked in an emulator against the page's preview, shell test |
> | V0.2-DM5CQ-6: multi-band scan switches HF / VHF-UHF (6 m, 4 m, 2 m, 70 cm, 23 cm) and lists best SWR and frequency per band; TARGET and MODE big and bold in Antenna Check; stronger Smith grid; marker colour per theme; 16 coax types in a two-column picker (Aircell 5/7, Ecoflex 10/10 Plus/15, H155, Hyperflex 10, Aircom Premium first); new bands 4 m, Freenet, PMR446, LPD 433 (Region 1 services list without MURS and GMRS/FRS); dark SWR colours in the DAY theme | new; simulator |
> | V0.2-DM5CQ-7: Cable Check in metres by default and a DATASHEET row (maker's loss at 146 MHz for the measured length); Antenna Check target as a cyan line with a pointer, IARU Region 1 band plan strip, trim hint in cm for a half-wave dipole; Saved Results in the SWR colours; a name after SAVE (12 characters, SKIP); 50-record log at 0x0805C800 (the old 20 at 0x08047800 still read); Tune beep Best / Pitch / Off; low-battery mark and tone; RE-CAL after a 10 C change; console `capture` (run-length screenshot); new PC page with finer grid, 2:1 points and width, compare, printable report, live view and screenshot | new; simulator, shell test, page tested against a mock unit |
> | V0.2-DM5CQ-8: THRU step above 1 GHz accepts PORT 2 down to -50 dB of the reflection tracking (23 cm read "no signal" with the cable on, HW 2.2); RF CHECK lists PORT 2 levels at 435, 900 and 1296 MHz; PC page shows its version | THRU limit from a hardware report; levels to be checked on HW 2.2 |
> | V0.2-DM5CQ-9: from upstream's DeepVNA line: SAVE takes a fresh whole sweep (robiaman's #241), Antenna trim by antenna type, the THRU level in dB beside "no signal"; the marker reads |Z| and phase (#70, DT_MARK_ALL). The V8 THRU limit is reverted; RF CHECK lists PORT 2 at all six frequencies. On HW 2.2 PORT 2 works up to 1.3 GHz: raw PORT 2 at 1 / 10 / 145 / 435 / 900 / 1296 MHz with a THRU cable 23540 / 23192 / 17945 / 15380 / 12870 / 17928, without 0 / 0 / 6 / 12 / 108 / 159 (the low V8 readings came from a bad cable connection) | simulator; PORT 2 levels from HW 2.2 |
> | V0.2-DM5CQ-10: RF CHECK's PORT 2 rows add S21 in dB from rf_measure_s21 (the IF part the sweep uses), next to the raw range: HW 2.2 reads a large PORT 2 range at 1296 MHz with a THRU cable, yet the THRU step at 1-1.3 GHz reports -51 dB | diagnostic; to be read on HW 2.2 |
> | V0.2-DM5CQ-11: the THRU step judges PORT 2 on its own on the F (weak under -25 dB raw S21, the mean raw level shown with "no signal"), not against the reflection tracking term: RF CHECK on HW 2.2 read raw S21 -5.4 to -8.0 dB with a THRU cable from 1 to 1296 MHz and -46 dB or less without, yet the old rule refused 1-1.3 GHz | from HW 2.2 readings; to be checked on the unit |
> | V1.0-DM5CQ-RC1: RE-CAL against the temperature stored with each calibration slot (in the call-sign record, so it survives switching off); R + jX chart grid as visible as the Smith chart's, X in its own colour in CONTRAST and PHOSPHOR | release candidate; full checklist on HW 2.2 before V1.0-DM5CQ |
> | V1.0-DM5CQ-RC2 to RC6: **PORT 2 only up to 1 GHz.** On HW 2.2 the THRU step heard 0 of 201 points at 1-1.3 GHz with a good THRU cable, also measured the way RF CHECK measures, while SWR there read 1.00 on a 50 ohm load. So a 1-1.3 GHz calibration ends after LOAD (no THRU step), and Loss / Gain and Filter Check show "Not above 1 GHz" for bands from 1 GHz up (23 cm, ADS-B 1090); SWR, Smith, R+jX and Antenna Check work there as before. The THRU step reads PORT 2 point by point as RF CHECK does, refuses under -15 dB (was -25 dB: a THRU cable with a loose centre pin passed and gave "+21 dB gain" on 6 m), and when it refuses it shows the middle point as the step and as RF CHECK read it, with the raw range, and how many points PORT 2 heard, and where | from HW 2.2 readings (25.12.2026) |
> | V1.0-DM5CQ-RC7: after switching on, PORT 2 stayed deaf (Loss / Gain on PMR446 "at least 60 dB" with the THRU cable on) until it had once been read in the 2 m band; then it heard up to 900 MHz until switched off (repeatable on HW 2.2). Before the first PORT 2 reading after start-up the firmware now reads PORT 2 at five points from 143 to 147 MHz itself | from HW 2.2 readings; to be checked on the unit |
> | V1.0-DM5CQ-RC8: PORT 2 also went deaf after a calibration's OPEN / SHORT / LOAD (THRU on LoRa/33cm: "PORT 2 hears 0 of 201"). The wake-up read at 143-147 MHz now comes before every run of PORT 2 readings: each sweep with S21, the THRU step, a PC scan with S21 (about 0.2 s each) | from HW 2.2 readings; to be checked on the unit |
> | V1.0-DM5CQ-RC9: every run of readings starts clean, whatever was read before: before each sweep, the THRU step, RF CHECK and each PC scan the Si5351 and the codec are set up from scratch, as after switching on (about 0.1 s) | DM5CQ's wish; to be checked on the unit |
> | V1.0-DM5CQ-RC10: a calibration step (OPEN, SHORT, LOAD) that reads wrong is read once more before the warning; the LOAD step now and then said "not a LOAD" with the LOAD on (HW 2.2). A wrong part still warns, about 3 s later | from HW 2.2 readings; simulator tests |
> | V1.0-DM5CQ-RC11: a reading without codec samples was stored as 0; one such point in a calibration gave an open PORT 1 "Z -30 - j12 ohm" and a false dip on 70 cm. Now a reading without samples is taken again (up to three times, PORT 1 and PORT 2), and a calibration reads every point twice, with a third reading deciding when the two differ by more than 3 %. Recalibrate after updating | from HW 2.2 readings; host test of the selection |
> | V1.0-DM5CQ-RC12: RC9's full reset of the Si5351 and the codec before every sweep is taken out again: with it PORT 1 went wrong on HW 2.2 (fresh calibration, 50 ohm load: SWR 2.32 at 21.6 ohm on 10 m, 1.00 to 1.05 changing elsewhere; up to RC8 the same load read 1.00 at 50.0 ohm on every band). The PORT 2 wake-up (RC8), the second reading of a step that looks wrong (RC10) and the retried readings with twice-read calibration points (RC11) stay. Recalibrate after updating | from HW 2.2 readings; to be checked on the unit |
> | V1.0-DM5CQ-RC13: the narrowest calibration wins, so an older This band only (10 m, 12 m) kept being used after a fresh HF ALL: a 50 ohm load read 33 ohm (SWR 1.51) on 12 m and 21.6 ohm on 10 m, 1.00 elsewhere. On the F (no DT_CAL_MANAGE) a whole range now clears the calibrations made here inside it; ones brought in from the stock firmware stay | from HW 2.2 readings; simulator test |
> | V1.0-DM5CQ: RC13 with the release number. New: Quickguide (how to measure well) and function list, German and English. Check the load and THRU cable with RF CHECK first: a load with no centre contact read like an open port and spoiled every calibration (SWR 1.40-1.53 instead of 1.00). Recalibrate all ranges after updating | release |
> | `info` answers `Board: NanoVNA-F` (NanoVNA-Saver's 1.5 GHz class, not F_V2), scan with mask 4 measures S21 | new; shell test |
>
> **Known limit (HW 2.2): PORT 2 (S21) measures up to 1 GHz only.** Above that, use PORT 1 (SWR, Smith, R+jX); in NanoVNA-Saver S21 is reliable up to 1 GHz only.
>
> All of V0.2-DM5CQ-4, -5 and -7 checked on HW 2.2 by DM5CQ ("alle Tests GO").
> Built with `-Os`, 161,904 bytes; the Makefile stops any file over 163,840 bytes, the most the stock
> bootloader takes (measured on HW 2.2). Settings and calibrations of earlier builds are kept.
> The simulator runs clean for this board (`-DDT_F1 -DDT_FV2_USB`, see LIESMICH-DM5CQ.md) and for all others.
> HW 2.3/3.x owners please report in [issue #52](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/52).
> Printable test checklist and quick guide: `dm5cq/NanoVNA-F_DipStick-DM5CQ_Test-Checklist_EN.pdf` (German: `..._Testcheckliste_DE.pdf`).
> Quickguide and function list: `dm5cq/NanoVNA-F_DipStick-DM5CQ_Quickguide_EN.pdf`, `dm5cq/NanoVNA-F_DipStick-DM5CQ_Function-List_EN.pdf` (German: `..._Quickguide_DE.pdf`, `..._Funktionsliste_DE.pdf`).
> All thanks to HamRadioDude (DipStick) and OE4JHW / AlpineRadioWaves (EasyVNA-TNG). German notes and the
> test list: `LIESMICH-DM5CQ.md`.

This folder is a DipStick build for the original NanoVNA-F: the 4.3 inch unit by BH5HNU / Deepelec,
hardware 2.2, 2.3, 3.1 and 3.2 (the DeepVNA 101). It is **not** for the NanoVNA-F V2 or V3, which
have their own files.

Nobody on the project owns one, so its owners tested it. On the first day V0.1 ran on six units,
hardware 2.3, 3.1 and 3.2 (the DeepVNA 101): calibration, a 50 ohm load, and antennas compared
against a RigExpert, another NanoVNA and the stock firmware. V0.2 adds the knob and the battery
gauge on hardware 3.2, and two 3.2 units passed every check of its last test. Reports and photos
are in [issue #52](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/52).

## The two files

| File | What it is |
|---|---|
| `NanoVNA-F_DipStick-V0.2.bin` (`make dipstick`) | DipStick itself: the same screens as the F V2 build, 50 kHz to 1.3 GHz. Experimental. |
| `NanoVNA-F_DipStick-check-1.bin` (`make`) | The hardware check: starts, draws one screen, reports what it finds. Does not measure, writes nothing. |
| `NanoVNA-F_DipStick-probe-3.bin` (`make probe`) | The hardware probe, for boards wired differently from the maker's public source: it puts the processor's weak pull-up, then pull-down, on every pin the firmware does not use, and shows which pins are held high or low from outside and which change while the knob is turned. It also reads the battery pin with PA15 low and high. It writes nothing. |
| `NanoVNA-F_DipStick-start-test-1.bin` (`make start`) | The start test, for units where DipStick shows nothing after the update (hardware 3.1 with bootloader v2.0.1 and LCD:0077): one long beep says the bootloader started the file, then it tries the screen three ways, with 1, 2 and 3 beeps. It writes nothing. |

## What is known, and what is not

Confirmed by the check file on real units: the clock crystal, the processor (STM32F103VE, 512 KB),
the screen (ID `00 80 00`, left as the bootloader set it up), the three keys, the pressure touch
screen, and that the signal source and the receiver chip answer.

Confirmed by V0.1 on real units: the readings, on HF, VHF/UHF and around 915 MHz. One owner's
20m antenna read 1.27 at 14.043 MHz on DipStick and 1.26 at 14.043 MHz on a RigExpert.

- The battery gauge: V0.2 reads it the way the stock firmware does on hardware 3.2. On other
  hardware, please say in issue #52 if it reads wrong.
- Hardware 2.2 has run V0.1 on one unit.
- On one unit the colors come out inverted: a black background with green keys. If yours does,
  run the check file and post a photo of its screen in issue #52, so the next version can set
  that screen up right.
- Hardware 3.1 units whose bootloader says v2.0.1 and asks for `update2.bin` have a different
  processor (STM32F205) and need a port of their own.
- No USB link to PC programs, and no call sign from the update drive.
- The backlight stays as the bootloader leaves it.

At start-up the build shows a "Signal check" line with two levels in dB. Please include it in
reports: it tells us whether the two receiver channels are alive.

## Trying it, and going back

1. First make sure you can put the stock firmware back: do one stock update and see the unit come
   back. Do not try this before that.
2. Rename the file to `update.bin`.
3. Hold the middle key while switching on. The unit shows up as a drive.
4. Copy `update.bin` to the drive, then switch off and on.
5. To go back: the same steps with the stock `update.bin` and `update.all`.

DipStick keeps its settings and calibrations at `0x0803C000`, a part of the flash the stock
firmware does not use (it keeps its own at `0x08078000`). The bootloader is never written.

## Where the code comes from

- `si5351_f.c`, `si5351_f.h` and `aic3204_f.c` are the maker's own drivers, from
  <https://github.com/flyoob/NanoVNA-F> (GPL v3, by BH5HNU, built on edy555's NanoVNA). Only their
  include lines were changed. Thank you to BH5HNU for publishing the source: this port would not
  exist without it.
- `rf_f1.c` is new: the chip bus, the sample stream from the codec, and one reading computed the
  maker's way.
- Everything else is shared with the F V2 port (`../NANOVNA_F_V2`), under `DT_F1`: the stock clock
  plan (12.288 MHz x 6), the buzzer pin held low, and a 1 to 1.3 GHz calibration range in place of
  the F V2's 1 to 3 GHz.
