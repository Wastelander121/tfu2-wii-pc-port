"""Makes the Vulkan renderer's shaders by hand (native_vulkan.bin in the game's folder).

    python tools/vk_shaders.py [the game's folder]

Normally not needed: the launcher makes them by itself when Vulkan is chosen. This does the same and says what went wrong.
It needs glslang.exe beside dol2c.py (tools/make_glslang.py builds it) or the Vulkan SDK. The shaders are never part of the
repository: don't add native_vulkan.bin to it. Without a folder it takes the one in disc_path.txt, or the one that this
tool's own folder was put in."""
import importlib.util
import os
import sys


def main():
    repo = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    folder, cfg = os.path.dirname(repo), os.path.join(repo, "disc_path.txt")
    if len(sys.argv) > 1:
        folder = sys.argv[1]
    elif os.path.isfile(cfg):
        with open(cfg, encoding="utf-8-sig") as f:
            folder = f.read().strip().strip('"')
    if not os.path.isfile(os.path.join(folder, "sys", "main.dol")):
        sys.exit("There's no sys\\main.dol in %s. Give the game's folder: python tools/vk_shaders.py <folder>" % (folder or "(nothing)"))
    s = importlib.util.spec_from_file_location("dol2c", os.path.join(repo, "dol2c.py"))
    d = importlib.util.module_from_spec(s)
    s.loader.exec_module(d)
    ok = d.vk_shaders([folder])
    print("Ready: %s" % os.path.join(folder, "native_vulkan.bin") if ok else "Not made.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
