# Turns the one virtual Wii Remote in TFU2's dol2c.py runtime into four (player 1 + up to 3 bots).
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()

def sub1(old, new):
    global s
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)

# 1. the per-remote variables: their declarations go, a struct takes them
drop = [
 "static uint64_t wm_when, wm_link_at;", "static uint64_t wm_ask_at, wm_hang_at;", "static int wm_hang_reason;",
 "static int wm_asking[2];", "static uint64_t wm_retry_at;", "static int wm_link_fails;", "static uint64_t wm_ask_conn_at;",
 "static int wm_reopens;", "static int wm_silent_relinks;", "static uint16_t wm_host_cid[2], wm_cid[2] = {0x0040, 0x0041};",
 "static int wm_cfg_in[2], wm_cfg_out[2];", "static uint64_t wm_cfg_at[2];", "static uint8_t wm_sig_id = 1, wm_mode = 0x30, wm_leds;",
 "static int wm_cont, wm_reporting;", "static uint64_t wm_next_report;", "static uint16_t wm_sent_buttons = 0xFFFF;",
 "static uint64_t wm_conn_at;", "static uint16_t wm_buttons;", "static int wm_ir_clock, wm_ir_on, wm_speaker;", "static int wm_rumble;",
 "static uint8_t wm_ir_reg[0x40];", "static uint8_t wm_spk_reg[16];", "static int wm_spk_mute;", "static int wm_ptr_vis;",
 "static float wm_ptr_x, wm_ptr_y;", "static int wm_ext = 1;", "static uint8_t ext_reg[256];", "static uint64_t nc_swing_t0;",
 "static uint8_t nc_x = 0x80, nc_y = 0x80, nc_cz;", "static int ext_nonzero_key;", "static uint8_t ext_ft[8], ext_sb[8];",
 "static int ext_tabs;", "static int wm_swing_kind, wm_swing_dir;", "static int wm_pose_rest, wm_pose_now;", "static uint64_t wm_swing_t0;",
 "static uint8_t wm_ask_id;", "static int wm_ask_rtx;",
]
for d in drop:
    lines = [m for m in re.finditer(r'(?m)^' + re.escape(d) + r'[^\n]*\n', s)]
    assert len(lines) == 1, d
    s = s.replace(lines[0].group(0), '', 1)
sub1("static int wm_scan, wm_state;", "static int wm_scan;")
sub1("static unsigned long long wm_reports, wm_user_presses, wm_auto_presses, wm_out_reports;",
     "static unsigned long long wm_reports, wm_user_presses, wm_auto_presses;")

fields = '''/* ---- four virtual Wii Remotes: player 1 (you) and up to 3 duel bots (native_bots.txt).
   Everything one remote has of its own is in WmDev; wm_cur says which one the code works on.
   It is per thread: every other thread (drawing, sound) always sees player 1. */
#define WM_DEVS 4
typedef struct {
    int wm_state, wm_hang_reason, wm_asking[2], wm_link_fails, wm_reopens, wm_silent_relinks, wm_cfg_in[2], wm_cfg_out[2];
    int wm_cont, wm_reporting, wm_ir_clock, wm_ir_on, wm_speaker, wm_rumble, wm_spk_mute, wm_ptr_vis, wm_ext;
    int ext_nonzero_key, ext_tabs, wm_swing_kind, wm_swing_dir, wm_pose_rest, wm_pose_now, wm_ask_rtx;
    uint64_t wm_when, wm_link_at, wm_ask_at, wm_hang_at, wm_retry_at, wm_ask_conn_at, wm_cfg_at[2], wm_next_report, wm_conn_at;
    uint64_t nc_swing_t0, wm_swing_t0, wm_open_at;
    unsigned long long wm_out_reports, wm_out0;
    uint16_t wm_host_cid[2], wm_cid[2], wm_sent_buttons, wm_buttons;
    uint8_t wm_sig_id, wm_mode, wm_leds, wm_ir_reg[0x40], wm_spk_reg[16], ext_reg[256], nc_x, nc_y, nc_cz, ext_ft[8], ext_sb[8], wm_ask_id;
    float wm_ptr_x, wm_ptr_y;
} WmDev;
static WmDev wm_dev[WM_DEVS] = {[0 ... WM_DEVS - 1] = {.wm_cid = {0x0040, 0x0041}, .wm_sig_id = 1, .wm_mode = 0x30,
                                                       .wm_sent_buttons = 0xFFFF, .wm_ext = 1, .nc_x = 0x80, .nc_y = 0x80}};
static _Thread_local int wm_cur;                          /* 0 = player 1 */
static int bots_n = -1;                                   /* duel bots wanted (native_bots.txt); -1 = not read yet */
'''
names = re.findall(r'\b((?:wm|ext|nc)_[a-z0-9_]+)\b(?=[\[,;])', fields.split('typedef struct {')[1].split('} WmDev;')[0])
macros = ''.join('#define %s (wm_dev[wm_cur].%s)\n' % (n, n) for n in names)
sub1("static int wm_scan;", fields + macros + "static int wm_scan;")

# remote's own address and connection handle
sub1("#define WM_HANDLE 0x0100", "#define WM_HANDLE (0x0100 + wm_cur)")
sub1("static const uint8_t wm_bd[6] = {0x79, 0x19, 0x02, 0x5B, 0x1D, 0x00};   /* its address, as HCI sends it */",
     "static const uint8_t wm_bds[WM_DEVS][6] = {{0x79, 0x19, 0x02, 0x5B, 0x1D, 0x00}, {0x7A, 0x19, 0x02, 0x5B, 0x1D, 0x00},\n"
     "                                           {0x7B, 0x19, 0x02, 0x5B, 0x1D, 0x00}, {0x7C, 0x19, 0x02, 0x5B, 0x1D, 0x00}};   /* addresses, as HCI sends them */\n"
     "#define wm_bd (wm_bds[wm_cur])")
# wm_watch's own memory, per remote
sub1("    static uint64_t open_at;\n    static unsigned long long out0;\n", "")
for a, b in (("{ open_at = 0; return; }", "{ wm_open_at = 0; return; }"),
             ("if (!open_at) { open_at = now; out0 = wm_out_reports; return; }", "if (!wm_open_at) { wm_open_at = now; wm_out0 = wm_out_reports; return; }"),
             ("wm_out_reports && wm_out_reports == out0 && now - open_at > 15 * T", "wm_out_reports && wm_out_reports == wm_out0 && now - wm_open_at > 15 * T"),
             ("        wm_silent_relinks++;\n        open_at = 0;", "        wm_silent_relinks++;\n        wm_open_at = 0;")):
    sub1(a, b)

# 2. the chip's commands: each to the remote it is about
sub1("static void bt_command(uint32_t data, uint32_t len)\n{\n    if (len < 3) return;",
     "static void bt_command_one(uint32_t data, uint32_t len);\n"
     "static int bots_want(void);\n"
     "static void bt_command(uint32_t data, uint32_t len)\n{\n"
     "    if (len < 3) return;\n"
     "    const uint16_t op = (uint16_t)(MEM_READ8(data) | MEM_READ8(data + 1) << 8);\n"
     "    uint8_t pr[8] = {0};\n"
     "    for (uint32_t i = 0; i < 8 && 3 + i < len; i++) pr[i] = MEM_READ8(data + 3 + i);\n"
     "    const int n = 1 + bots_want(), h = (pr[0] | pr[1] << 8) & 0x0FFF;\n"
     "    int dv = 0;\n"
     "    if (op == 0x0409 || op == 0x040A || op == 0x0419) {           /* about a remote's address */\n"
     "        for (int i = 0; i < n; i++) if (!memcmp(pr, wm_bds[i], 6)) dv = i;\n"
     "    } else if (op == 0x0406 || op == 0x0411 || op == 0x0413 || op == 0x041B || op == 0x041D || op == 0x041F || op == 0x040F ||\n"
     "               op == 0x080D || op == 0x0C37 || op == 0x0801 || op == 0x0803 || op == 0x0804) {   /* about a connection */\n"
     "        if (h >= 0x0100 && h < 0x0100 + n) dv = h - 0x0100;\n"
     "    }\n"
     "    if (op == 0x0C0D && n > 1) {                          /* stored pairing keys: the bots' ones too */\n"
     "        for (int i = 1; i < n; i++) { uint8_t k[23] = {1}; memcpy(k + 1, wm_bds[i], 6); memcpy(k + 7, wm_key, 16); bt_ev_params(0x15, k, 23); }\n"
     "    }\n"
     "    wm_cur = dv;\n"
     "    bt_command_one(data, len);\n"
     "    wm_cur = 0;\n"
     "    if (op == 0x0C1A)                                     /* listening for remotes: the bots connect too, a little later */\n"
     "        for (int i = 1; i < n; i++) {\n"
     "            wm_cur = i;\n"
     "            if (wm_scan && !wm_state && !wm_when) wm_when = tb_now() + (uint64_t)(2 + 2 * i) * 60750000u;\n"
     "            wm_cur = 0;\n"
     "        }\n"
     "}\n"
     "static void bt_command_one(uint32_t data, uint32_t len)\n{\n    if (len < 3) return;")
# the data from the game: to the remote whose connection it is
sub1("            if (h == WM_HANDLE && wm_state == 2) wm_acl_from_host(a + 4, dl < (int)k - 4 ? dl : (int)k - 4);",
     "            if (h >= 0x0100 && h < 0x0100 + 1 + bots_want()) {\n"
     "                wm_cur = h - 0x0100;\n"
     "                if (wm_state == 2) wm_acl_from_host(a + 4, dl < (int)k - 4 ? dl : (int)k - 4);\n"
     "                wm_cur = 0;\n"
     "            }")

# 3. the console's paired list: the bots are paired remotes too
sub1('''static int dinf_add_remote(uint8_t *dinf)
{
    uint8_t want[6];
    for (int i = 0; i < 6; i++) want[i] = wm_bd[5 - i];
    int changed = 0;
    for (int e = 0; e < 2; e++) {
        uint8_t *d = dinf + 1 + (e ? 10 * 0x46 : 0);''',
'''static int dinf_add_remote(uint8_t *dinf)
{
    int changed = 0;
    const int nd = 1 + bots_want();
    for (int r = 0; r < nd; r++)
    for (int e = 0; e < 2; e++) {
        uint8_t want[6];
        for (int i = 0; i < 6; i++) want[i] = wm_bds[r][5 - i];
        uint8_t *d = dinf + 1 + (e ? 10 * 0x46 : 0) + r * 0x46;''')
sub1("    if (dinf[0] < 1) { dinf[0] = 1; changed = 1; }", "    if (dinf[0] < nd) { dinf[0] = (uint8_t)nd; changed = 1; }")

# 4. a bot's speaker sounds nowhere
sub1("static void spk_feed(const uint8_t *d, int len)          /* one report 18: its sound bytes */\n{",
     "static void spk_feed(const uint8_t *d, int len)          /* one report 18: its sound bytes */\n{\n    if (wm_cur) return;                                   /* (a bot's speaker: nobody hears it) */")

# 5. the bots get their turn in the tick
sub1("static void wm_tick(uint64_t now)\n{\n    wm_watch(now);",
     "static void bots_tick(uint64_t now);\nstatic void wm_tick(uint64_t now)\n{\n    bots_tick(now);\n    wm_watch(now);")
open(p, 'w', encoding='utf-8').write(s)
print('patched;', len(names), 'per-remote fields')
