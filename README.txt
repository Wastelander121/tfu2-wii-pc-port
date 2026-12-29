Star Wars: The Force Unleashed II - PC (a native PC version of the Wii game, US release SFUE64)

This is an unofficial fan project. No game files are included, and none will ever be provided. Bring your own copy.
- No game data is included.
- The port extracts nothing. You extract your disc once with Dolphin. The game's archives stay packed after that: the port
  reads them in place and never changes them.

HOW TO INSTALL: you only need TFU2PC.exe and your own copy of the game.

1. Download TFU2PC.exe from github.com/philippberk3l-ops/tfu2-wii-pc-port/releases (the latest release).
2. Extract your own disc with Dolphin: right-click the game > Properties > Filesystem > right-click the disc >
   Extract Entire Disc. You get a folder with sys\main.dol and files\ in it.
3. Put TFU2PC.exe in that folder (or next to it, if the folder is called DATA) and double-click it. The launcher
   window opens: press LAUNCH (or START on a controller).
4. Nothing else to install.
   Then TFU2PC.exe translates the game's code into PC code and builds TFU2Native.exe. That takes a few minutes the
   first time; afterwards it starts in seconds.

KEEPS LEARNING: when the game reaches code that wasn't translated yet, it runs it at once (a little slower) and notes it.
When you close the game, TFU2PC.exe builds it in for the next time, so leave its window open until it is done.

PROCESSOR: it needs AVX2 and FMA (Intel Core from the 4th generation, 2013, on; AMD from 2015 on, and every Ryzen).

VERSION: the version is in VERSION.txt (TFU2PC_update\VERSION.txt once it runs). CHANGELOG.txt says what changed in each
version. A newer TFU2PC.exe puts its newer translator in by itself the next time you start it.

CONTROLS: keyboard and mouse, or a controller. F1 shows and hides the help bar with your buttons, and the console
window lists all keys when the game starts. The controller layout is like the Xbox 360 version (Xbox / PlayStation):
  A / Cross = jump           X / Square = attack        B / Circle = Force push      Y / Triangle = lightning
  RT / R2 = grip             LT / L2 = block            LB / L1 = dash               right stick = camera
  LT + X / L2 + Square = saber throw     LT + B / L2 + Circle = repulse     LT + Y / L2 + Triangle = mind trick
  X, then B / Square, then Circle = lightsaber special     RB / R1 (middle mouse button) = lock on, with the new camera
  hold X / Square = stronger attack: launch an enemy and follow him up (then X, B or Y in the air), or a slam to the ground when already in the air
  In multiplayer duels: B / Circle = secondary attack, Y or RT / Triangle or R2 = special (hold to charge),
  LB or RB / L1 or R1 = dash, D-pad up = taunt; keyboard: E secondary, Q or C special, Shift dash, 1 taunt

MORE PLAYERS: whoever presses first is player 1. Others join with Back + Start together on a controller, or left click +
Space on the keyboard and mouse. With duel bots on, a new player takes a bot's place.

DUEL BOTS: in multiplayer, Wii Remotes 2 to 4 can be played by the PC. Choose how many (none to 3) in the launcher's
Settings. They pick random characters; for fixed ones, write names in the character: line of native_bots.txt
(vader, kota ... one per bot).

FILES IT MAKES next to the game: TFU2PC_update (the translator), TFU2PC_recomp and TFU2PC_build (the translated code and
the build), TFU2Native.exe, TFU2PC_saves, native_*.txt (settings and reports; native_report.txt says what happened in the
last run), native_vulkan.bin (the Vulkan renderer's shaders), native_fsr3.dll and native_fsr3_*.bin (the FSR 3 upscaler). The game files themselves are never changed.

CREDITS: Wastelander121 (github.com/Wastelander121/tfu2-wii-pc-port) made the saves and movies work, and made the Xbox 360
controller layout, several players on one PC, the new camera with lock-on, stronger attacks, bots that fight, running new code without a restart, costumes in the pause menu,
the Vulkan renderer, anti-aliasing (with TAA), FSR 3 upscaling, faster drawing and loading, smooth 60 FPS, the Cheats page, many bug fixes and
many of the launcher's settings. The launcher window's look (side bar, LAUNCH button, controller hints), the release layout (one exe to download, README.txt, CHANGELOG.txt and VERSION.txt beside it) and the 0.x.y
version numbers follow xbenjames' Star Wars Battlefront III PC port (github.com/xbenjames/SWBF3-PC); no code from it is
used. Thanks also to the Dolphin emulator project (for TFU2PC_font_western.bin and the Wii hardware notes), SMAA (anti-aliasing, by Jorge Jimenez and others, MIT licence, text in dol2c.py), Zig (the C compiler the exe carries, MIT licence: ZIG_LICENSE.txt), glslang (the Khronos
Group's compiler for the Vulkan renderer's shaders; the exe carries its source, unchanged: GLSLANG_LICENSE.txt), the Khronos Group's
Vulkan headers (a small part, changed, Apache License 2.0: VULKAN_LICENSE.txt), AMD's
FidelityFX SDK (the FSR 3 upscaler, MIT licence: FIDELITYFX_LICENSE.txt; the exe carries the part of its source that is used,
unchanged) and PyInstaller.

LEGAL: not affiliated with, endorsed by or sponsored by Lucasfilm, LucasArts, Disney, Nintendo or any other rights
holder. Star Wars, The Force Unleashed and all related names and marks belong to their owners. Wii is a trademark of
Nintendo. This release holds only original code (the launcher and the translator) and TFU2PC_font_western.bin, a free
stand-in for the Wii's system font made by the Dolphin project from Droid Sans (Apache License 2.0, see
TFU2PC_font_license.txt). It contains no game code, game data or assets. Provided as it is, with no warranty.
RIGHTS HOLDERS: if Nintendo, Lucasfilm, Disney or any other rights holder has a problem with this project, please contact me
first: open an issue at github.com/philippberk3l-ops/tfu2-wii-pc-port/issues and I'll answer. If you want it gone,
I'll take it down myself.
Source code: github.com/philippberk3l-ops/tfu2-wii-pc-port
