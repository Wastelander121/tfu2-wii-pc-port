Star Wars: The Force Unleashed II - PC (a native PC version of the Wii game, US release SFUE64)

This is an unofficial fan project. No game files are included, and none will ever be provided. Bring your own copy.

HOW TO INSTALL: you need TFU2PC.exe (and TFU2Menu.exe, the start menu) and your own copy of the game.

1. Download TFU2PC.exe and TFU2Menu.exe from github.com/philippberk3l-ops/tfu2-wii-pc-port/releases (the latest release).
2. Extract your own disc with Dolphin: right-click the game > Properties > Filesystem > right-click the disc >
   Extract Entire Disc. You get a folder with sys\main.dol and files\ in it.
3. Put TFU2PC.exe and TFU2Menu.exe in that folder (or next to it, if the folder is called DATA) and double-click
   TFU2Menu.exe. Press LAUNCH (or START on a controller). Without the menu, double-click TFU2PC.exe.
4. The first time, it needs the Zig C compiler. Install it once with:  winget install zig.zig
   Then TFU2PC.exe translates the game's code into PC code and builds TFU2Native.exe. That takes a few minutes the
   first time; afterwards it starts in seconds.

KEEPS LEARNING: when the game reaches code that wasn't translated yet, it notes it, closes, and TFU2PC.exe builds it in
and starts the game again by itself. So it is normal that the window closes and comes back now and then: just leave
TFU2PC.exe open. If you start TFU2Native.exe directly, it opens TFU2PC.exe by itself when it learns something.

PROCESSOR: it needs AVX2 and FMA (Intel Core from the 4th generation, 2013, on; AMD from 2015 on, and every Ryzen).

VERSION: the version is in VERSION.txt (TFU2PC_update\VERSION.txt once it runs). CHANGELOG.txt says what changed in each
version. A newer TFU2PC.exe puts its newer translator in by itself the next time you start it.

CONTROLS: keyboard and mouse, or a controller. F1 shows and hides the help bar with your buttons, and the console
window lists all keys when the game starts. With a PlayStation controller the game's prompts show PlayStation buttons. Force powers are laid out like The Force Unleashed on PS2: one button per power.

DUEL BOTS (experimental): in multiplayer, Wii Remotes 2 to 4 can be played by the PC. native_bots.txt (made the first time) sets how
many bots join (0 to 3). The character: line (random, or vader, kota ... one per bot) is experimental: the bots don't
pick their characters on the select screen yet.

FILES IT MAKES next to the game: TFU2PC_update (the translator), TFU2PC_recomp and TFU2PC_build (the translated code and
the build), TFU2Native.exe, TFU2PC_saves, native_*.txt (settings and reports; native_report.txt says what happened in the
last run). The game files themselves are never changed.

CREDITS: the start menu's look (side bar, LAUNCH button, controller hints), the release layout (one exe to download, README.txt, CHANGELOG.txt and VERSION.txt beside it) and the 0.x.y
version numbers follow xbenjames' Star Wars Battlefront III PC port (github.com/xbenjames/SWBF3-PC); no code from it is
used. Thanks also to the Dolphin emulator project (for TFU2PC_font_western.bin and the Wii hardware notes), Zig and PyInstaller.

LEGAL: not affiliated with, endorsed by or sponsored by Lucasfilm, LucasArts, Disney, Nintendo or any other rights
holder. Star Wars, The Force Unleashed and all related names and marks belong to their owners. Wii is a trademark of
Nintendo. This release holds only original code (the launcher and the translator) and TFU2PC_font_western.bin, a free
stand-in for the Wii's system font made by the Dolphin project from Droid Sans (Apache License 2.0, see
TFU2PC_font_license.txt). It contains no game code, game data or assets. Provided as it is, with no warranty.
Source code: github.com/philippberk3l-ops/tfu2-wii-pc-port
