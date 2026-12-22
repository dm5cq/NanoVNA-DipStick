/*
 * DipStick for the original NanoVNA-F, DM5CQ fork: call sign, measurement log, tune beep, RF check.
 * #included by NANOVNA_F_V2/dipstick.c after dt_ui.c (DT_F1 only). GPL v3 or later, like DipStick.
 *
 * Flash, after DipStick's own 44 KB (FLASH2_BASE + 0xB000 = 0x08047000, see hw.h), well below the
 * stock firmware's settings at 0x08078000:
 *   0x08047000  2 KB   call sign
 *   0x08047800 20 KB   measurement log: 20 records of 1 KB, two to a sector, newest overwrites oldest
 * A PC reads the log with the console's "dump" command (tools/dm5cq/messungen.html).
 */

#define F1_CALL_ADDR  (FLASH2_BASE + 0xB000u)
#define F1_LOG_ADDR   (FLASH2_BASE + 0xB800u)
#define F1_LOG_N      20
#define F1_LOG_SIZE   0x400u
#define F1_CALL_MAGIC 0x4C4C4143u              /* "CALL" */
#define F1_LOG_MAGIC  0x51434D44u              /* "DMCQ" */
#define F1_LOG_PTS    201

typedef struct {
  uint32_t magic;
  char call[12];
} f1_call_t;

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
} f1_log_t;
_Static_assert(sizeof(f1_log_t) <= F1_LOG_SIZE, "a log record fits 1 KB");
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

int dt_f1_call_save(const char *s) {
  f1_call_t c;
  memset(&c, 0, sizeof c);
  c.magic = F1_CALL_MAGIC;
  for (int i = 0; i < 11 && s[i]; i++) c.call[i] = s[i];
  if (!flash2_erase(F1_CALL_ADDR, FLASH2_SECTOR)) return 0;
  if (!flash2_write(F1_CALL_ADDR, &c, sizeof c)) return 0;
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
static char f1_rfc_txt[10][24];
int dt_f1_rfcheck(const char *rows[][2]) {
  static const char *const lab[6] = {"1 MHz", "10 MHz", "145 MHz", "435 MHz", "900 MHz", "1296 MHz"};
  int n = 0;
  rf_diag_t d;
  float if_hz = 0;
  for (int i = 0; i < 6; i++) {
    rf_set_freq(f1_rfc_hz[i]);
    int ok = rf_diag(480, &d);
    char *p = f1_rfc_txt[n];
    if (!ok) memcpy(p, "no samples", 11);
    else { memcpy(p, "REF ", 4); p = fmt_int(p + 4, d.ref_pp); memcpy(p, "  PORT ", 7); p = fmt_int(p + 7, d.dut_pp); *p = 0; }
    if (i == 1) if_hz = d.if_hz;
    rows[n][0] = lab[i]; rows[n][1] = f1_rfc_txt[n]; n++;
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
