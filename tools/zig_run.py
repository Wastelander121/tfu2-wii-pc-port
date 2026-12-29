"""Runs Zig for the launcher, make_fsr3.py and make_glslang.py.

Now and then Windows doesn't let Zig write a file in its cache, and the very next try works. So a step that fails
because of the cache is tried up to 3 times. An error in the code itself is reported at once.
"""
import subprocess
import time

CACHE_ERRORS = ("checking cache", "cache check failed", "cache manifest", "unable to update cache", "manifest_create",
                "sub-compilation of ")                       # (Zig's own words)


def zig_run(cmd, **how):
    """subprocess.run, its output caught as text (how: like there)"""
    for wait in (1, 3, 0):
        p = subprocess.run(cmd, text=True, errors="replace", **how)
        said = (p.stdout or "") + (p.stderr or "")
        if not p.returncode or not wait or not any(e in said for e in CACHE_ERRORS):
            return p
        time.sleep(wait)
