# Security and transparency

Everything in the releases is built from the code in this repository, and you can check that yourself.

## What the programs do

- **The launcher** (`TFU2PC.exe`, built from `tools/launcher.py`) reads your own extracted disc, runs the translator
  (`dol2c.py`) on it, compiles the result with the Zig compiler installed on your PC, and starts the game it built.
  It writes only into the game's folder (`TFU2PC_update`, `TFU2PC_recomp`, `TFU2PC_build`, `TFU2Native.exe`,
  `native_*.txt`).
- **The game** (`TFU2Native.exe`, built on your PC) reads the game files, and writes its saves, settings and reports
  into the same folder. When it learns new code, it starts the launcher next to it.

## What they never do

- No network: nothing connects to the internet, nothing is downloaded, no data is sent anywhere. (You can check:
  there's no socket, HTTP or download call in `dol2c.py` or `tools/launcher.py`.)
- No changes to Windows: no registry writes, no services, no start-up entries, no administrator rights needed.
- The game files themselves are never changed.
- The only programs started are Zig (to compile), the game it built, and the launcher.

## Checking a release

- Every release lists the SHA-256 checksum of each file. In PowerShell: `Get-FileHash TFU2PC.exe`
- The exe is the Python launcher packed with PyInstaller, with `dol2c.py` and the font inside it. You can rebuild it from
  this repository with `tools/make_release.py` and compare, or skip the exe and run `python tools/launcher.py` directly.
- The release exes aren't signed with a certificate, so Windows SmartScreen or an antivirus may warn about an unknown
  program. That is common for PyInstaller programs. If you'd rather not run it, use the Python script instead.

## Reporting a problem

If you find a security problem, please open an issue on this repository (without game files), or a private security
advisory under the repository's Security tab.
