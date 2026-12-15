import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
anchor="/* About 100 times a second: connect when the game listens, read the buttons, send reports. */"
assert s.count(anchor)==1
bots=r'''/* ---- duel bots: Wii Remotes 2-4 with a Nunchuk, played by the runtime (native_bots.txt: how many, 0-3).
   Outside a fight a bot presses A now and then (to join and to pick its fighter); in a fight it
   moves, attacks in bursts and uses its Force powers the way a Wii player would: Nunchuk shake =
   push, B + Nunchuk shake = lightning, the remote on its side = block, C = jump. */
static int bots_want(void)
{
    if (bots_n >= 0) return bots_n;
    if (!nand_root[0]) return 0;
    char path[1200];
    snprintf(path, sizeof path, "%s/../native_bots.txt", nand_root);
    int n = 1;
    FILE *f = fopen(path, "rb");
    if (f) { char w = 0; if (fread(&w, 1, 1, f) == 1 && w >= '0' && w <= '3') n = w - '0'; fclose(f); }
    else if ((f = fopen(path, "wb"))) {
        fputs("1\n\nThe first number: how many duel bots join multiplayer (0 to 3). They are Wii Remotes 2, 3 and 4.\n"
              "0 = no bots. Change it while the game is closed.\n", f);
        fclose(f);
    }
    return bots_n = n;
}
typedef struct { uint32_t rng; uint64_t move_t, act_t, act_end, next_a; int sx, sy, act; uint16_t sent_b; uint32_t sent_nc; } BotMind;
static BotMind bot_m[WM_DEVS];
static unsigned long long bot_reports, bot_acts[6];
static uint32_t bot_rand(BotMind *m) { m->rng = m->rng * 1664525u + 1013904223u; return m->rng >> 8; }
static void bot_think(int i, uint64_t now)
{
    const uint64_t T = 60750000u;
    BotMind *m = &bot_m[i];
    if (!m->rng) m->rng = 0x9E3779B9u * (uint32_t)(i + 1) ^ (uint32_t)now;
    uint16_t b = 0;
    uint8_t cz = 0;
    if (!in_fight) {                                      /* menus: A now and then, 0.15 s long */
        if (now >= m->next_a) m->next_a = now + T * 5 / 2 + bot_rand(m) % (T / 2);
        if (m->next_a - now > T * 5 / 2 - T * 3 / 20) b |= WB_A;
        m->sx = m->sy = 0;
        wm_pose_rest = 0;
    } else {
        if (now >= m->move_t) {                           /* a new way to go every 0.6-1.8 s */
            const int r = (int)(bot_rand(m) % 8);
            static const int dx[8] = {0, 70, 99, 70, 0, -70, -99, -70}, dy[8] = {99, 70, 0, -70, -99, -70, 0, 70};
            m->sx = dx[r]; m->sy = dy[r];
            if (bot_rand(m) % 5 == 0) m->sx = m->sy = 0;  /* sometimes stand */
            m->move_t = now + T * 3 / 5 + bot_rand(m) % (T * 6 / 5);
        }
        if (now >= m->act_t) {                            /* what to do next */
            const uint32_t r = bot_rand(m) % 100;
            m->act = r < 45 ? 1 : r < 60 ? 2 : r < 72 ? 3 : r < 82 ? 4 : r < 92 ? 5 : 0;   /* attack, push, lightning, jump, block, wait */
            const uint64_t len = m->act == 1 ? T * 6 / 5 : m->act == 3 ? T * 3 / 4 : m->act == 5 ? T * 4 / 5 : T / 5;
            m->act_end = now + len;
            m->act_t = m->act_end + T / 5 + bot_rand(m) % (T / 2);
            bot_acts[m->act]++;
            if (m->act == 2) nc_swing_t0 = now;           /* push: one Nunchuk shake */
        }
        const int busy = now < m->act_end;
        if (busy && m->act == 1 && (now / (T / 8)) % 2) b |= WB_A;                    /* attack: A, A, A ... */
        if (busy && m->act == 3) { b |= WB_B; if (now - nc_swing_t0 > T / 3) nc_swing_t0 = now; }   /* lightning */
        if (busy && m->act == 4 && m->act_end - now > T / 10) cz |= 2;               /* jump */
        wm_pose_rest = busy && m->act == 5 ? 2 : 0;                                   /* block */
    }
    wm_pose_now = wm_pose_rest;
    wm_buttons = b;
    nc_cz = cz;
    nc_x = (uint8_t)(0x80 + m->sx); nc_y = (uint8_t)(0x80 + m->sy);
}
static void bots_tick(uint64_t now)
{
    const int n = 1 + bots_want();
    static uint64_t last;
    const int beat = now - last >= 60750000u / 100u;
    if (beat) last = now;
    for (int i = 1; i < n; i++) {
        wm_cur = i;
        wm_watch(now);
        if (wm_scan && wm_state == 0 && wm_when && now >= wm_when) { wm_connect(); bt_pump(); ipc_update(); }
        if (wm_state == 2 && (!wm_link_at || now >= wm_link_at) && !wm_open(1)) {
            wm_link_at = 0;
            unsigned before = bt_acl_n;
            wm_link(now);
            if (bt_acl_n != before) { bt_pump(); ipc_update(); }
        }
        if (beat && wm_reporting && wm_open(1) && bt_acl_n <= 32) {
            BotMind *m = &bot_m[i];
            bot_think(i, now);
            const uint32_t nc = (uint32_t)nc_x << 16 | (uint32_t)nc_y << 8 | nc_cz;
            if (wm_buttons != m->sent_b || nc != m->sent_nc || wm_swing_kind || now - nc_swing_t0 < 60750000u / 4 ||
                (wm_cont && now >= wm_next_report)) {
                m->sent_b = wm_buttons; m->sent_nc = nc;
                wm_sent_buttons = wm_buttons;
                wm_next_report = now + 60750000u / 100u;
                wm_send_input();
                bot_reports++;
                bt_pump();
                ipc_update();
            }
        }
        wm_cur = 0;
    }
}

'''
s=s.replace(anchor, bots+anchor)
open(p,'w',encoding='utf-8').write(s); print('bots added')
