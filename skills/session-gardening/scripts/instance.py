"""Describe the local T3 host of this agent, never another desktop or browser."""
import json
import os
from pathlib import Path


def ancestors():
    pid = os.getppid()
    for _ in range(24):
        if pid <= 1:
            break
        proc = Path("/proc") / str(pid)
        try:
            parent = int((proc / "stat").read_bytes().rsplit(b")", 1)[1].split()[1])
            if proc.stat().st_uid != os.getuid():
                break
            yield proc, (proc / "exe").readlink()
            pid = parent
        except (OSError, ValueError, IndexError):
            break


def open_paths(proc):
    try:
        for fd in (proc / "fd").iterdir():
            try:
                yield fd.readlink()
            except OSError:
                continue
    except OSError:
        return


def appimage(proc):
    # The agent may not inherit APPIMAGE from the desktop backend.
    try:
        for field in (proc / "environ").read_bytes().split(b"\0"):
            if field.startswith(b"APPIMAGE=/"):
                return os.fsdecode(field.split(b"=", 1)[1])
    except OSError:
        pass
    return None


def inspect():
    home = os.environ.get("T3CODE_HOME")
    expected = Path(home) / "userdata" if home and os.path.isabs(home) else None
    databases, profiles = set(), set()
    desktop = image = None
    if Path("/proc/self").exists() and hasattr(os, "getuid"):
        for proc, exe in ancestors():
            name = exe.name.lower()
            t3 = name.startswith(("t3code", "t3-code", "t3 code", "elephant-code"))
            if not t3 and name not in ("node", "nodejs", "t3", "electron", "bun"):
                continue
            for path in open_paths(proc):
                if not path.is_absolute():
                    continue
                if path.name == "statev2.sqlite" and path.parent.name == "userdata":
                    databases.add(path)
                if (t3 or name == "electron") and path.parts[-3:] == ("Local Storage", "leveldb", "LOCK"):
                    root = path.parents[2]
                    if "Partitions" not in root.parts:
                        profiles.add(root)
            if t3:
                desktop = desktop or exe
                image = image or appimage(proc)
    configs = {db.parent for db in databases}
    if expected and (not configs or expected.resolve() not in configs):
        configs.add(expected.resolve())
    config = next(iter(configs)) if len(configs) == 1 else None
    names = ("settings.json", "client-settings.json", "desktop-settings.json", "keybindings.json")
    return {
        "thread": os.environ.get("T3CODE_THREAD_ID"),
        "appImage": image,
        "desktopExecutable": desktop,
        "electronProfiles": sorted(profiles),
        "T3CODE_HOME": home,
        "openSessionDatabases": sorted(databases),
        "configDir": config,
        "configFiles": [n for n in names if config and (config / n).is_file()],
        "conflict": len(configs) > 1 or len(profiles) > 1,
    }


if __name__ == "__main__":
    print(json.dumps(inspect(), default=str, indent=2))
