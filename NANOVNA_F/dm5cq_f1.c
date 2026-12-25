/*
 * DipStick for the original NanoVNA-F, DM5CQ fork: call sign, measurement log, tune beep, RF check.
 * #included by NANOVNA_F_V2/dipstick.c after dt_ui.c (DT_F1 only). GPL v3 or later, like DipStick.
 *
 * Flash, after DipStick's own 44 KB (FLASH2_BASE + 0xB000 = 0x08047000, see hw.h), well below the
 * stock firmware's settings at 0x08078000:
 *   0x08047000  2 KB   call sign
 *   0x08047800 20 KB   measurement log up to DM5CQ-6 (no longer used)
 *   0x0804C800 64 KB   start picture
 *   0x0805C800 50 KB   measurement log from DM5CQ-7: 50 records of 1 KB, two to a sector, newest overwrites oldest
 * A PC reads the log with the console's "dump" command (tools/dm5cq/messungen.html).
 */

#define F1_CALL_ADDR  (FLASH2_BASE + 0xB000u)
#define F1_LOG_ADDR   (FLASH2_BASE + 0x20800u)    /* 0x0805C800 */
#define F1_LOG_N      50
#define F1_LOG_SIZE   0x400u
#define F1_CALL_MAGIC 0x4C4C4143u              /* "CALL" */
#define F1_LOG_MAGIC  0x51434D44u              /* "DMCQ" */
#define F1_LOG_PTS    201
#define F1_NAME_LEN   14          /* 12 letters, the end, one spare: an even size for half-word writes */

typedef struct {
  uint32_t magic;
  char call[12];
  int8_t cal_temp[8];                  /* DM5CQ-12: processor C when each calibration slot was made; -128 none */
} f1_call_t;
#define F1_TEMP_NONE (-128)

/* One saved measurement. The PC turns it into a picture, a CSV table and a Touchstone .s1p file. */
typedef struct {
  uint32_t magic;
  uint16_t seq, n;                     /* record number (rises by one each save), points */
  uint32_t f0, f1;                     /* first and last frequency, Hz (points evenly spaced) */
  uint16_t swr100, saved_seq;          /* best SWR x 100; the number of the same result in SAVED */
  uint32_t f_dip;                      /* where the best SWR is */
  char call[12];                       /* the call sign at the time */
  char band[8];                        /* band name, e.g. "20m" */
  uint16_t theme, pad;
  int16_t g[F1_LOG_PTS][2];            /* calibrated reflection, re and im x 32767 / 2 (|G| up to 2) */
  char name[F1_NAME_LEN];              /* DM5CQ-7: a name typed after SAVE; left erased (0xFF) until then */
} f1_log_t;
_Static_assert(sizeof(f1_log_t) <= F1_LOG_SIZE, "a log record fits 1 KB");
_Static_assert(offsetof(f1_log_t, name) == 852 && (offsetof(f1_log_t, name) & 1) == 0, "the name where messungen.html reads it");
_Static_assert(offsetof(f1_log_t, call) == 24 && offsetof(f1_log_t, band) == 36 && offsetof(f1_log_t, g) == 48,
               "the layout tools/dm5cq/messungen.html reads");
_Static_assert(F1_LOG_ADDR + F1_LOG_N * F1_LOG_SIZE <= FLASH2_BASE + FLASH2_SIZE, "the log is inside the flash area");

static void f1_call_load(void) {
  const f1_call_t *c = (const f1_call_t *)F1_CALL_ADDR;
  if (c->magic != F1_CALL_MAGIC) return;
  int n = 0;
  while (n < 11 && c->call[n] >= 0x20 && c->call[n] < 0x7F) { dt_owner[n] = c->call[n]; n++; }
  dt_owner[n] = 0;
}

/* The record as it stands, ready to change: an old one (before DM5CQ-12, 16 bytes) has no temperatures */
static void f1_call_get(f1_call_t *c) {
  const f1_call_t *o = (const f1_call_t *)F1_CALL_ADDR;
  memset(c, 0, sizeof *c);
  c->magic = F1_CALL_MAGIC;
  for (int i = 0; i < 8; i++) c->cal_temp[i] = F1_TEMP_NONE;
  if (o->magic != F1_CALL_MAGIC) return;
  memcpy(c->call, o->call, sizeof c->call);
  for (int i = 0; i < 8; i++) if ((uint8_t)o->cal_temp[i] != 0xFF) c->cal_temp[i] = o->cal_temp[i];
}
static int f1_call_put(const f1_call_t *c) {
  if (!flash2_erase(F1_CALL_ADDR, FLASH2_SECTOR)) return 0;
  return flash2_write(F1_CALL_ADDR, c, sizeof *c);
}
int dt_f1_call_save(const char *s) {
  f1_call_t c;
  f1_call_get(&c);
  memset(c.call, 0, sizeof c.call);
  for (int i = 0; i < 11 && s[i]; i++) c.call[i] = s[i];
  if (!f1_call_put(&c)) return 0;
  f1_call_load();
  if (!s[0]) dt_owner[0] = 0;
  return 1;
}

static const f1_log_t *f1_log(int i) { return (const f1_log_t *)(F1_LOG_ADDR + (uint32_t)i * F1_LOG_SIZE); }

/* Save the sweep on screen (measured[0], calibrated). Returns its number, or 0 if it could not be kept. */
int dt_f1_log_add(const char *band, uint16_t saved_seq, float swr, uint32_t f_dip) {
  int slot = 0;
  uint16_t seq = 0;
  for (int i = 0; i < F1_LOG_N; i++) {
    const f1_log_t *r = f1_log(i);
    if (r->magic == F1_LOG_MAGIC && r->seq >= seq) { seq = r->seq; slot = i + 1; }
  }
  if (slot >= F1_LOG_N) slot = 0;
  f1_log_t *r = (f1_log_t *)spi_buffer;               /* free outside of drawing, 1 KB is plenty */
  _Static_assert(sizeof(f1_log_t) <= sizeof spi_buffer, "spi_buffer holds a record");
  memset(r, 0, sizeof *r);
  r->magic = F1_LOG_MAGIC;
  r->seq = (uint16_t)(seq + 1) ? (uint16_t)(seq + 1) : 1;
  r->n = (uint16_t)(sweep_points < F1_LOG_PTS ? sweep_points : F1_LOG_PTS);
  r->f0 = frequency0; r->f1 = frequency1;
  r->swr100 = swr < 600.0f ? (uint16_t)(swr * 100.0f + 0.5f) : 65535;
  r->saved_seq = saved_seq; r->f_dip = f_dip;
  r->theme = DT_CFG_THEME;
  for (int i = 0; i < 11 && dt_owner[i]; i++) r->call[i] = dt_owner[i];
  for (int i = 0; band && i < 7 && band[i]; i++) r->band[i] = band[i];
  for (int i = 0; i < r->n; i++)
    for (int k = 0; k < 2; k++) {
      float v = measured[0][i][k] * 16383.0f;
      r->g[i][k] = (int16_t)(v > 32767.0f ? 32767 : v < -32767.0f ? -32767 : v);
    }
  memset(r->name, 0xFF, sizeof r->name);              /* written later by dt_f1_log_name, if one is typed */
  uint32_t a = F1_LOG_ADDR + (uint32_t)slot * F1_LOG_SIZE;
  if (!(slot & 1) && !flash2_erase(a, FLASH2_SECTOR)) return 0;   /* the first of a sector: the sector is wiped */
  if ((slot & 1) && f1_log(slot)->magic != 0xFFFFFFFFu) {        /* second half not empty: wipe, keeping the first */
    uint8_t *keep = (uint8_t *)spi_buffer + F1_LOG_SIZE;          /* spi_buffer is 15 KB: room for both */
    memcpy(keep, (const void *)(a - F1_LOG_SIZE), F1_LOG_SIZE);
    if (!flash2_erase(a - F1_LOG_SIZE, FLASH2_SECTOR)) return 0;
    if (((const f1_log_t *)keep)->magic == F1_LOG_MAGIC && !flash2_write(a - F1_LOG_SIZE, keep, sizeof(f1_log_t))) return 0;
  }
  if (!flash2_write(a, r, sizeof *r)) return 0;
  return r->seq;
}

/* DM5CQ-7: the name typed after SAVE, into the erased name field of record seq */
int dt_f1_log_name(uint16_t seq, const char *s) {
  for (int i = 0; i < F1_LOG_N; i++) {
    const f1_log_t *r = f1_log(i);
    if (r->magic != F1_LOG_MAGIC || r->seq != seq || (uint8_t)r->name[0] != 0xFF) continue;
    char nm[F1_NAME_LEN];
    memset(nm, 0, sizeof nm);
    for (int k = 0; k < F1_NAME_LEN - 1 && s[k]; k++) nm[k] = s[k];
    return flash2_write((uint32_t)&r->name[0], nm, sizeof nm);
  }
  return 0;
}
/* The name of the log record that belongs to saved result saved_seq, or NULL */
const char *dt_f1_saved_name(uint16_t saved_seq) {
  static char out[F1_NAME_LEN];
  const f1_log_t *best = 0;
  for (int i = 0; i < F1_LOG_N; i++) {
    const f1_log_t *r = f1_log(i);
    if (r->magic == F1_LOG_MAGIC && r->saved_seq == saved_seq && (!best || r->seq > best->seq)) best = r;
  }
  if (!best || (uint8_t)best->name[0] == 0xFF || !best->name[0]) return 0;
  int n = 0;
  while (n < F1_NAME_LEN - 1 && best->name[n] >= 0x20 && best->name[n] < 0x7F) { out[n] = best->name[n]; n++; }
  out[n] = 0;
  return n ? out : 0;
}

/* A calibration fits the temperature it was made at. DM5CQ-12: the processor's temperature is kept in flash
   with each calibration slot (with the call sign), so RE-CAL compares with the calibration in use even after
   switching off. A slot made before DM5CQ-12 has none: then the temperature at switch-on stands in, as in -7.
   Checked every 30 s; RE-CAL at 10 C or more either way. */
static int16_t f1_boot_temp = -100, f1_temp_now = -100;
static uint32_t f1_temp_ms;
static int f1_temp_c(void) { int mv = rf_chip_temp_mv(); return mv ? 25 + (1430 - mv) * 10 / 43 : -100; }
void dt_f1_cal_done(int slot) {
  int t = f1_temp_c();
  f1_temp_now = (int16_t)t; f1_temp_ms = now_ms() | 1u;
  if (slot < 0 || slot >= 8 || t == -100) return;
  f1_call_t c;
  f1_call_get(&c);
  c.cal_temp[slot] = (int8_t)(t < -100 ? -100 : t > 127 ? 127 : t);
  f1_call_put(&c);
}
int dt_f1_cal_drift(void) {
  if (!f1_temp_ms || now_ms() - f1_temp_ms >= 30000u) {
    f1_temp_now = (int16_t)f1_temp_c(); f1_temp_ms = now_ms() | 1u;
    if (f1_boot_temp == -100) f1_boot_temp = f1_temp_now;
  }
  int ref = f1_boot_temp;
  const f1_call_t *c = (const f1_call_t *)F1_CALL_ADDR;
  if (c->magic == F1_CALL_MAGIC && dt_loaded_slot >= 0 && dt_loaded_slot < 8) {
    int8_t t = c->cal_temp[dt_loaded_slot];
    if ((uint8_t)t != 0xFF && t != F1_TEMP_NONE) ref = t;
  }
  if (ref == -100 || f1_temp_now == -100) return 0;
  int d = f1_temp_now - ref;
  return d >= 10 || d <= -10;
}

/* Tune beep: a short tone that stops by itself (dt_f1_tick, from the main loop) */
static uint32_t f1_beep_end;
void dt_f1_beep(uint32_t hz, uint32_t ms) {
  if (DT_F1_BEEP_OFF) return;
  buzzer_tone(hz);
  f1_beep_end = now_ms() + ms;
  if (!f1_beep_end) f1_beep_end = 1;
}
static void dt_f1_tick(void) {
  if (f1_beep_end && (int32_t)(now_ms() - f1_beep_end) >= 0) { buzzer_tone(0); f1_beep_end = 0; }
}

/* RF check (from EasyVNA-TNG-F): the receiver's raw levels at six frequencies, the IF, the processor's
   temperature, the battery and the USB link. Rows are "label|value" for the list screen. */
static const uint32_t f1_rfc_hz[6] = {1000000u, 10000000u, 145000000u, 435000000u, 900000000u, 1296000000u};
static char f1_rfc_txt[16][24];
/* DM5CQ RC3: one PORT 2 reading at f exactly as RF CHECK takes it (raw range first, then S21 over 10 ms). For a
   refused THRU step, to tell a firmware difference from a cable. Returns dB (-99: nothing). */
int dt_f1_thru_probe(freq_t f, int *pp) {
  cf_t t;
  rf_fresh();
  rf_p2_wake();
  rf_set_freq(f);
  *pp = rf_p2_pp();
  if (!rf_measure_s21(&t, 480, 0)) return -99;
  float m = t.re * t.re + t.im * t.im;
  float db = m > 1e-10f ? 10.0f * log10f(m) : -99.0f;
  return (int)(db < 0 ? db - 0.5f : db + 0.5f);
}
int dt_f1_rfcheck(const char *rows[][2]) {
  static const char *const lab[6] = {"1 MHz", "10 MHz", "145 MHz", "435 MHz", "900 MHz", "1296 MHz"};
  int n = 0;
  rf_diag_t d;
  float if_hz = 0;
  rf_fresh();                                       /* DM5CQ RC9: a clean start */
  for (int i = 0; i < 6; i++) {
    rf_set_freq(f1_rfc_hz[i]);
    int ok = rf_diag(480, &d);
    char *p = f1_rfc_txt[n];
    if (!ok) memcpy(p, "no samples", 11);
    else { memcpy(p, "REF ", 4); p = fmt_int(p + 4, d.ref_pp); memcpy(p, "  PORT ", 7); p = fmt_int(p + 7, d.dut_pp); *p = 0; }
    if (i == 1) if_hz = d.if_hz;
    rows[n][0] = lab[i]; rows[n][1] = f1_rfc_txt[n]; n++;
  }
  /* PORT 2 at all six frequencies: the raw range (pp) and, DM5CQ-10, what the sweep really uses: the 5 kHz IF
     part against the reference, as S21 in dB (rf_measure_s21, the same call as the sweep). HW 2.2 with a THRU
     cable read pp 12870..23540 up to 1296 MHz, but the THRU step at 1-1.3 GHz said -51 dB: this shows which. */
  for (int i = 0; i < 6; i++) {
    static const char *const lab2[6] = {"P2 1 MHz", "P2 10 MHz", "P2 145 MHz", "P2 435 MHz", "P2 900 MHz", "P2 1296 MHz"};
    rf_set_freq(f1_rfc_hz[i]);
    int pp = rf_p2_pp();
    cf_t t; float db = -99.0f;
    if (rf_measure_s21(&t, 480, 0)) { float m = t.re * t.re + t.im * t.im; db = m > 1e-10f ? 10.0f * log10f(m) : -99.0f; }
    char *p = f1_rfc_txt[n]; memcpy(p, "pp ", 3); p = fmt_int(p + 3, pp); memcpy(p, "  ", 2); p += 2;
    int d10 = (int)(db * 10.0f + (db < 0 ? -0.5f : 0.5f));
    if (d10 < 0) { *p++ = '-'; d10 = -d10; }
    p = fmt_int(p, d10 / 10); *p++ = '.'; *p++ = (char)('0' + d10 % 10); memcpy(p, " dB", 4);
    rows[n][0] = lab2[i]; rows[n][1] = f1_rfc_txt[n]; n++;
  }
  { char *p = f1_rfc_txt[n]; p = fmt_int(p, (int32_t)(5000.0f + if_hz)); memcpy(p, " Hz", 4);
    rows[n][0] = "IF (5000 Hz)"; rows[n][1] = f1_rfc_txt[n]; n++; }
  { int mv = rf_chip_temp_mv(); char *p = f1_rfc_txt[n];
    if (mv) { int c = 25 + (1430 - mv) * 10 / 43; p = fmt_int(p, c); memcpy(p, " C (approx.)", 13); } else memcpy(p, "-", 2);
    rows[n][0] = "Processor"; rows[n][1] = f1_rfc_txt[n]; n++; }
  { int mv = adc_vbat_read(); char *p = f1_rfc_txt[n];
    p = fmt_int(p, mv); memcpy(p, dt_charging() ? " mV  CHARGING" : " mV", dt_charging() ? 14 : 4);
    rows[n][0] = "Battery"; rows[n][1] = f1_rfc_txt[n]; n++; }
  rows[n][0] = "USB";
  rows[n][1] = !usb_host_present() ? "no cable / no PC" : usb_connected() ? "CONNECTED" : "cable in, port not set up";
  n++;
  return n;
}

/* ---------------- start picture (DM5CQ) ----------------
   64 KB from FLASH2_BASE + 0x10800 (0x0804C800). A header, then the picture in runs of one of 16
   colours: two bytes a run, colour in the top 4 bits, length - 1 (0..4095) in the other 12, left to
   right and top to bottom. Made and sent by tools/dm5cq/bootbild.html with the console's "logo". */
#define F1_LOGO_ADDR  (FLASH2_BASE + 0x10800u)
#define F1_LOGO_SIZE  0x10000u
#define F1_LOGO_MAGIC 0x4F474F4Cu              /* "LOGO" */
#define F1_LOGO_MAXW  480
#define F1_LOGO_MAXH  520
typedef struct {
  uint32_t magic, size;                        /* size: bytes of runs after this header */
  uint16_t w, h;
  uint32_t sum;                                /* FNV-1a of the runs */
  uint16_t pal[16];                            /* RGB565 */
} f1_logo_t;
_Static_assert(sizeof(f1_logo_t) == 48, "the header tools/dm5cq/bootbild.html writes");
_Static_assert(F1_LOGO_ADDR + F1_LOGO_SIZE <= FLASH2_BASE + FLASH2_SIZE, "the picture is inside the flash area");

static uint32_t f1_fnv(const uint8_t *p, uint32_t n) {
  uint32_t h = 2166136261u;
  while (n--) h = (h ^ *p++) * 16777619u;
  return h;
}
static const f1_logo_t *f1_logo_ok(void) {
  const f1_logo_t *L = (const f1_logo_t *)F1_LOGO_ADDR;
  if (L->magic != F1_LOGO_MAGIC || !L->w || L->w > F1_LOGO_MAXW || !L->h || L->h > F1_LOGO_MAXH ||
      L->size < 2 || L->size > F1_LOGO_SIZE - sizeof *L) return NULL;
  if (f1_fnv((const uint8_t *)(L + 1), L->size) != L->sum) return NULL;
  return L;
}
/* Draws the picture centred, its top at y0. Returns its bottom line, or 0 if there is none. */
int dt_f1_logo_draw(int y0) {
  const f1_logo_t *L = f1_logo_ok();
  if (!L) return 0;
  uint16_t pal[16];
  for (int i = 0; i < 16; i++) pal[i] = (uint16_t)((L->pal[i] >> 8) | (L->pal[i] << 8));   /* as lcd_blit_swapped wants */
  const uint8_t *d = (const uint8_t *)(L + 1);
  uint16_t *row = spi_buffer;
  int w = L->w, h = L->h, x0 = (LCD_W - w) / 2, x = 0, y = 0;
  for (uint32_t i = 0; i + 1 < L->size && y < h; i += 2) {
    uint16_t c = pal[d[i] >> 4];
    int len = (((d[i] & 15) << 8) | d[i + 1]) + 1;
    while (len-- && y < h) {
      row[x++] = c;
      if (x == w) { lcd_blit_swapped(x0, y0 + y, w, 1, row); x = 0; y++; }
    }
  }
  return y0 + h;
}
void dt_f1_logo_info(char *b) {
  const f1_logo_t *L = f1_logo_ok();
  if (!L) { memcpy(b, "logo none", 10); return; }
  char *p = b;
  memcpy(p, "logo ", 5); p = fmt_int(p + 5, L->w); *p++ = 'x'; p = fmt_int(p, L->h);
  *p++ = ' '; p = fmt_int(p, (int32_t)L->size); memcpy(p, " bytes", 7);
}
int dt_f1_logo_begin(void) {
  for (uint32_t a = 0; a < F1_LOGO_SIZE; a += FLASH2_SECTOR)        /* a sector at a time: USB is served between */
    if (!flash2_erase(F1_LOGO_ADDR + a, FLASH2_SECTOR)) return 0;
  return 1;
}
int dt_f1_logo_write(uint32_t off, const uint8_t *d, int n) {
  if ((off & 1) || n <= 0 || off >= F1_LOGO_SIZE || (uint32_t)n > F1_LOGO_SIZE - off) return 0;
  for (int i = 0; i < n; i++) if (((const uint8_t *)F1_LOGO_ADDR)[off + i] != 0xFF) return 0;   /* only into wiped flash */
  return flash2_write(F1_LOGO_ADDR + off, d, (uint32_t)n);
}
int dt_f1_logo_check(void) { return f1_logo_ok() != NULL; }
int dt_f1_logo_clear(void) { return flash2_erase(F1_LOGO_ADDR, FLASH2_SECTOR); }
